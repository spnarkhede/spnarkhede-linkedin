#!/usr/bin/env node
import http from "node:http";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { loadCatalog, DEFAULT_ROOT } from "./catalog.js";
import { checkBearer, createAudit, createRateLimiter, readConfig } from "./security.js";
import { createLinkedInServer } from "./server.js";

const MAX_BODY_BYTES = 1_000_000;
const LOOPBACK = new Set(["127.0.0.1", "::1", "localhost"]);

function usage() {
  process.stderr.write(
    [
      "spnarkhede-linkedin-mcp",
      "",
      "  node src/index.js           run over stdio (default)",
      "  node src/index.js --http    run over streamable HTTP at /mcp",
      "",
      "Environment: LINKEDIN_SKILLS_ROOT, PRIVATE_PROMPTS_DIR, PROTECTED, MCP_AUTH_TOKEN,",
      "PORT, HOST, RATE_LIMIT, MAX_BRIEF_CHARS, ALLOWED_ORIGINS. See mcp-server/README.md.",
      "",
    ].join("\n"),
  );
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size > MAX_BODY_BYTES) {
        reject(Object.assign(new Error("Request body too large"), { status: 413 }));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => {
      try {
        const raw = Buffer.concat(chunks).toString("utf8");
        resolve(raw ? JSON.parse(raw) : undefined);
      } catch {
        reject(Object.assign(new Error("Invalid JSON"), { status: 400 }));
      }
    });
    req.on("error", reject);
  });
}

function send(res, status, body, headers = {}) {
  res.writeHead(status, { "content-type": "application/json", "cache-control": "no-store", ...headers });
  res.end(JSON.stringify(body));
}

async function runStdio(config, catalog) {
  const audit = createAudit();
  const allow = createRateLimiter({ limit: config.rateLimit });
  const server = createLinkedInServer(catalog, {
    protectedMode: config.protectedMode,
    maxBriefChars: config.maxBriefChars,
    audit,
    allow,
    caller: "stdio",
  });
  await server.connect(new StdioServerTransport());
  audit("started", { transport: "stdio", skills: catalog.skills.size, protectedMode: config.protectedMode });
}

async function runHttp(config, catalog) {
  if (!LOOPBACK.has(config.host) && !config.token) {
    throw new Error("Refusing to listen on a non-loopback HOST without MCP_AUTH_TOKEN.");
  }
  const audit = createAudit();
  const allow = createRateLimiter({ limit: config.rateLimit });

  const listener = http.createServer(async (req, res) => {
    const caller = req.socket.remoteAddress ?? "unknown";
    try {
      const url = new URL(req.url ?? "/", "http://localhost");

      if (url.pathname === "/healthz" && req.method === "GET") {
        return send(res, 200, { status: "ok", skills: catalog.skills.size });
      }
      if (url.pathname !== "/mcp") return send(res, 404, { error: "Not found" });

      const origin = req.headers.origin;
      if (origin && !config.allowedOrigins.includes(origin)) {
        audit("origin_denied", { caller });
        return send(res, 403, { error: "Origin not allowed" });
      }
      if (!checkBearer(req.headers.authorization, config.token)) {
        audit("auth_failed", { caller });
        return send(res, 401, { error: "Unauthorized" }, { "www-authenticate": "Bearer" });
      }
      if (req.method !== "POST") {
        return send(res, 405, { error: "Use POST" }, { allow: "POST" });
      }
      if (!allow(caller)) {
        audit("rate_limited", { caller });
        return send(res, 429, { error: "Too many requests" }, { "retry-after": "60" });
      }

      const body = await readBody(req);
      // Stateless: each request gets its own server and transport.
      const server = createLinkedInServer(catalog, {
        protectedMode: config.protectedMode,
        maxBriefChars: config.maxBriefChars,
        audit,
        allow: () => true,
        caller,
      });
      const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined });
      res.on("close", () => {
        transport.close();
        server.close();
      });
      await server.connect(transport);
      await transport.handleRequest(req, res, body);
    } catch (error) {
      const status = error.status ?? 500;
      audit("error", { caller, status, message: status === 500 ? "internal" : error.message });
      if (!res.headersSent) send(res, status, { error: status === 500 ? "Internal error" : error.message });
    }
  });

  await new Promise((resolve) => listener.listen(config.port, config.host, resolve));
  audit("started", {
    transport: "http",
    host: config.host,
    port: config.port,
    skills: catalog.skills.size,
    auth: Boolean(config.token),
    protectedMode: config.protectedMode,
  });
  return listener;
}

async function main() {
  const args = process.argv.slice(2);
  if (args.includes("--help") || args.includes("-h")) return usage();

  const config = readConfig();
  const catalog = loadCatalog({ root: config.root ?? DEFAULT_ROOT, privateDir: config.privateDir });
  if (!catalog.skills.size) throw new Error("No skills were found. Set LINKEDIN_SKILLS_ROOT to the repository folder.");

  if (args.includes("--http")) await runHttp(config, catalog);
  else await runStdio(config, catalog);
}

main().catch((error) => {
  process.stderr.write(`${error.message}\n`);
  process.exit(1);
});
