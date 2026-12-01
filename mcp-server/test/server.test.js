import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { InMemoryTransport } from "@modelcontextprotocol/sdk/inMemory.js";
import { loadCatalog, extractMode, searchSkills } from "../src/catalog.js";
import { createLinkedInServer, buildWorkflowPacket } from "../src/server.js";
import { WORKFLOWS, WORKFLOW_IDS, WHOLE_SKILL_COUNT } from "../src/workflows.js";
import { checkBearer, createRateLimiter } from "../src/security.js";

const catalog = loadCatalog();

async function connect(options) {
  const server = createLinkedInServer(catalog, options);
  const client = new Client({ name: "test", version: "0" });
  const [a, b] = InMemoryTransport.createLinkedPair();
  await Promise.all([server.connect(a), client.connect(b)]);
  return client;
}

const textOf = (result) => result.content[0].text;

test("catalog has the four plugins and every skill", () => {
  assert.equal(catalog.plugins.length, 4);
  const master = catalog.plugins.find((p) => p.name === "spnarkhede-linkedin-master");
  assert.equal(master.skills.length, 32);
  assert.equal(catalog.skills.size, catalog.plugins.reduce((n, p) => n + p.skills.length, 0));
  assert.ok(catalog.skills.size >= 77);
});

test("27 whole-skill workflows plus 14 modes are mapped", () => {
  assert.equal(WHOLE_SKILL_COUNT, 27);
  assert.equal(WORKFLOW_IDS.length, 41);
  assert.equal([...WORKFLOWS.values()].filter((w) => w.mode).length, 14);
});

test("every workflow id builds a packet from a real master skill", () => {
  for (const id of WORKFLOW_IDS) {
    const packet = buildWorkflowPacket(catalog, id, "my brief");
    assert.ok(packet, `workflow ${id} did not resolve`);
    assert.match(packet, /<brief>\nmy brief\n<\/brief>/);
    assert.match(packet, /<instructions>/);
  }
});

test("a mode workflow returns only its own mode", () => {
  const packet = buildWorkflowPacket(catalog, "content_calendar", "x");
  assert.match(packet, /Mode: `content_calendar`/);
  assert.doesNotMatch(packet, /Mode: `viral_post_generator`/);
  assert.doesNotMatch(packet, /Copyright \(c\)/);
});

test("extractMode keeps shared sections and drops other modes", () => {
  const body = "# T\n\nintro\n\n## Mode: `a`\nA body\n\n## Mode: `b`\nB body\n\n## Rules\nshared\n\n---\n\nCopyright";
  const out = extractMode(body, "b");
  assert.match(out, /intro/);
  assert.match(out, /B body/);
  assert.match(out, /shared/);
  assert.doesNotMatch(out, /A body/);
  assert.equal(extractMode(body, "missing"), null);
});

test("search finds skills by description words", () => {
  const hits = searchSkills(catalog, "headline");
  assert.ok(hits.length > 0);
  assert.ok(hits.every((h) => h.plugin && h.name));
});

test("tools work end to end over MCP", async () => {
  const client = await connect();
  const tools = (await client.listTools()).tools.map((t) => t.name);
  for (const name of ["run_linkedin_workflow", "list_linkedin_workflows", "list_plugins", "list_skills", "search_skills", "get_skill"]) {
    assert.ok(tools.includes(name), `missing tool ${name}`);
  }

  const run = await client.callTool({
    name: "run_linkedin_workflow",
    arguments: { workflow: "attention_grabbing_headline", brief: "Data engineer in Berlin" },
  });
  assert.ok(!run.isError);
  assert.match(textOf(run), /Data engineer in Berlin/);

  const bad = await client.callTool({
    name: "run_linkedin_workflow",
    arguments: { workflow: "does_not_exist", brief: "x" },
  });
  assert.ok(bad.isError);

  const list = JSON.parse(textOf(await client.callTool({ name: "list_linkedin_workflows", arguments: {} })));
  assert.equal(list.length, 41);

  const plugins = JSON.parse(textOf(await client.callTool({ name: "list_plugins", arguments: {} })));
  assert.equal(plugins.length, 4);
});

test("resources and prompts expose every skill", async () => {
  const client = await connect();
  const resources = (await client.listResources()).resources;
  assert.equal(resources.length, catalog.skills.size);
  const read = await client.readResource({ uri: resources[0].uri });
  assert.ok(read.contents[0].text.length > 50);
  const prompts = (await client.listPrompts()).prompts;
  assert.equal(prompts.length, catalog.skills.size);
});

test("protected mode hides raw skills but keeps workflows", async () => {
  const client = await connect({ protectedMode: true });
  const tools = (await client.listTools()).tools.map((t) => t.name);
  assert.ok(!tools.includes("get_skill"));
  assert.ok(tools.includes("run_linkedin_workflow"));
  await assert.rejects(client.listResources());
  await assert.rejects(client.listPrompts());
});

test("oversized briefs are rejected", async () => {
  const client = await connect({ maxBriefChars: 10 });
  const result = await client.callTool({
    name: "run_linkedin_workflow",
    arguments: { workflow: "linkedin_banner", brief: "x".repeat(11) },
  });
  assert.ok(result.isError);
});

test("private overlay replaces the public body", () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "private-"));
  fs.writeFileSync(path.join(dir, "linkedin-banner.md"), "PRIVATE INSTRUCTIONS");
  const overlaid = loadCatalog({ privateDir: dir });
  assert.equal(overlaid.skills.get("linkedin-banner").body, "PRIVATE INSTRUCTIONS");
  assert.equal(overlaid.skills.get("linkedin-banner").overridden, true);
  assert.notEqual(catalog.skills.get("linkedin-banner").body, "PRIVATE INSTRUCTIONS");
  fs.rmSync(dir, { recursive: true });
});

test("bearer check and rate limiter", () => {
  assert.equal(checkBearer(undefined, ""), true);
  assert.equal(checkBearer("Bearer secret", "secret"), true);
  assert.equal(checkBearer("Bearer wrong!", "secret"), false);
  assert.equal(checkBearer(undefined, "secret"), false);

  let now = 0;
  const allow = createRateLimiter({ limit: 2, windowMs: 1000, now: () => now });
  assert.ok(allow("a") && allow("a"));
  assert.equal(allow("a"), false);
  assert.ok(allow("b"));
  now = 1001;
  assert.ok(allow("a"));
});
