import crypto from "node:crypto";

/** Constant-time bearer token check. An empty expected token means auth is off. */
export function checkBearer(header, expected) {
  if (!expected) return true;
  if (typeof header !== "string" || !header.startsWith("Bearer ")) return false;
  const given = Buffer.from(header.slice(7));
  const want = Buffer.from(expected);
  if (given.length !== want.length) return false;
  return crypto.timingSafeEqual(given, want);
}

/** Fixed-window rate limiter keyed by caller (IP or session). */
export function createRateLimiter({ limit = 60, windowMs = 60_000, now = Date.now } = {}) {
  const hits = new Map();
  return function allow(key) {
    if (!limit) return true;
    const time = now();
    const entry = hits.get(key);
    if (!entry || time - entry.start >= windowMs) {
      hits.set(key, { start: time, count: 1 });
      return true;
    }
    entry.count += 1;
    if (hits.size > 10_000) {
      for (const [k, v] of hits) if (time - v.start >= windowMs) hits.delete(k);
    }
    return entry.count <= limit;
  };
}

/**
 * Audit logger. It writes one JSON line per event to stderr (stdout carries the
 * stdio protocol). It never records brief text, only its length.
 */
export function createAudit(write = (line) => process.stderr.write(`${line}\n`)) {
  return function audit(event, fields = {}) {
    write(JSON.stringify({ time: new Date().toISOString(), event, ...fields }));
  };
}

export function readConfig(env = process.env) {
  const int = (value, fallback) => {
    const n = Number.parseInt(value ?? "", 10);
    return Number.isFinite(n) && n >= 0 ? n : fallback;
  };
  return {
    root: env.LINKEDIN_SKILLS_ROOT || null,
    privateDir: env.PRIVATE_PROMPTS_DIR || null,
    protectedMode: ["1", "true", "yes"].includes(String(env.PROTECTED ?? "").toLowerCase()),
    token: env.MCP_AUTH_TOKEN || "",
    port: int(env.PORT, 3333),
    host: env.HOST || "127.0.0.1",
    rateLimit: int(env.RATE_LIMIT, 60),
    maxBriefChars: int(env.MAX_BRIEF_CHARS, 20_000),
    allowedOrigins: (env.ALLOWED_ORIGINS || "").split(",").map((s) => s.trim()).filter(Boolean),
  };
}
