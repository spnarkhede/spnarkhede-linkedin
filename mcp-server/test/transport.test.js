// Starts the real server as a child process over stdio and over HTTP.
import assert from "node:assert/strict";
import test from "node:test";
import { spawn } from "node:child_process";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const entry = new URL("../src/index.js", import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, "$1");

test("stdio transport lists tools and runs a workflow", async () => {
  const transport = new StdioClientTransport({ command: process.execPath, args: [entry], stderr: "ignore" });
  const client = new Client({ name: "stdio-test", version: "0" });
  await client.connect(transport);
  const tools = (await client.listTools()).tools.map((t) => t.name);
  assert.ok(tools.includes("run_linkedin_workflow"));
  const result = await client.callTool({
    name: "run_linkedin_workflow",
    arguments: { workflow: "linkedin_post_writer", brief: "Launch of my new report" },
  });
  assert.match(result.content[0].text, /Launch of my new report/);
  await client.close();
});

test("http transport enforces the bearer token and serves MCP", async () => {
  const port = 38000 + Math.floor(Math.random() * 1000);
  const child = spawn(process.execPath, [entry, "--http"], {
    env: { ...process.env, PORT: String(port), MCP_AUTH_TOKEN: "test-token", HOST: "127.0.0.1" },
    stdio: ["ignore", "ignore", "pipe"],
  });
  try {
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error("server did not start")), 8000);
      child.stderr.on("data", (d) => {
        if (String(d).includes('"started"')) {
          clearTimeout(timer);
          resolve();
        }
      });
      child.on("exit", () => reject(new Error("server exited")));
    });

    const base = `http://127.0.0.1:${port}`;
    assert.equal((await fetch(`${base}/healthz`)).status, 200);
    assert.equal((await fetch(`${base}/mcp`, { method: "POST", body: "{}" })).status, 401);
    assert.equal(
      (await fetch(`${base}/mcp`, { method: "POST", headers: { authorization: "Bearer test-token", origin: "https://evil.example" }, body: "{}" })).status,
      403,
    );

    const client = new Client({ name: "http-test", version: "0" });
    await client.connect(
      new StreamableHTTPClientTransport(new URL(`${base}/mcp`), {
        requestInit: { headers: { authorization: "Bearer test-token" } },
      }),
    );
    const list = JSON.parse((await client.callTool({ name: "list_plugins", arguments: {} })).content[0].text);
    assert.equal(list.length, 4);
    await client.close();
  } finally {
    child.kill();
  }
});
