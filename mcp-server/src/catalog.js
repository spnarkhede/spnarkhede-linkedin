import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import YAML from "yaml";

const here = path.dirname(fileURLToPath(import.meta.url));
export const DEFAULT_ROOT = path.resolve(here, "..", "..");

const FRONTMATTER = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/;
const SAFE_NAME = /^[a-z0-9][a-z0-9-]*$/;

export function parseSkill(text) {
  const match = FRONTMATTER.exec(text);
  if (!match) return { meta: {}, body: text.trim() };
  let meta = {};
  try {
    meta = YAML.parse(match[1]) ?? {};
  } catch {
    meta = {};
  }
  return { meta, body: match[2].trim() };
}

/**
 * Splits a grouped skill into its shared preamble and "## Mode: `id`" sections.
 * Returns null for the mode when it does not exist.
 */
export function extractMode(body, mode) {
  // Drop the copyright trailer, then split on every level-2 heading.
  const [content] = body.split(/^---\s*$/m);
  const blocks = content.split(/^(?=## )/m);
  const modeOf = (block) => {
    const heading = /^## Mode:\s*`?([A-Za-z0-9_ -]+?)`?\s*$/m.exec(block);
    return heading ? heading[1] : null;
  };
  if (!blocks.some((block) => modeOf(block) === mode)) return null;
  // Shared blocks (title, intro, Rules) are kept. Only the requested mode is kept.
  return blocks
    .filter((block) => modeOf(block) === null || modeOf(block) === mode)
    .map((block) => block.trim())
    .join("\n\n");
}

function readPrivate(privateDir, skillName) {
  if (!privateDir || !SAFE_NAME.test(skillName)) return null;
  const file = path.join(privateDir, `${skillName}.md`);
  try {
    return fs.readFileSync(file, "utf8").trim();
  } catch {
    return null;
  }
}

/**
 * Reads every plugins/<plugin>/skills/<skill>/SKILL.md under root.
 * A skill file in `privateDir` (named <skill>.md) replaces the public body.
 */
export function loadCatalog({ root = DEFAULT_ROOT, privateDir = null } = {}) {
  const pluginsDir = path.join(root, "plugins");
  const plugins = [];
  const skills = new Map();

  if (!fs.existsSync(pluginsDir)) {
    throw new Error(`Plugins folder not found: ${pluginsDir}`);
  }

  for (const pluginName of fs.readdirSync(pluginsDir).sort()) {
    const pluginDir = path.join(pluginsDir, pluginName);
    const skillsDir = path.join(pluginDir, "skills");
    if (!fs.statSync(pluginDir).isDirectory() || !fs.existsSync(skillsDir)) continue;

    let manifest = {};
    try {
      manifest = JSON.parse(
        fs.readFileSync(path.join(pluginDir, ".claude-plugin", "plugin.json"), "utf8"),
      );
    } catch {
      manifest = {};
    }

    const names = [];
    for (const skillName of fs.readdirSync(skillsDir).sort()) {
      const file = path.join(skillsDir, skillName, "SKILL.md");
      if (!SAFE_NAME.test(skillName) || !fs.existsSync(file)) continue;
      const { meta, body } = parseSkill(fs.readFileSync(file, "utf8"));
      const privateBody = readPrivate(privateDir, skillName);
      skills.set(skillName, {
        name: skillName,
        plugin: pluginName,
        description: String(meta.description ?? "").trim(),
        body: privateBody ?? body,
        overridden: privateBody !== null,
      });
      names.push(skillName);
    }

    plugins.push({
      name: pluginName,
      version: manifest.version ?? "",
      description: manifest.description ?? "",
      skills: names,
    });
  }

  return { plugins, skills };
}

export function searchSkills(catalog, query, limit = 10) {
  const terms = query.toLowerCase().split(/\s+/).filter(Boolean);
  if (!terms.length) return [];
  const scored = [];
  for (const skill of catalog.skills.values()) {
    const name = skill.name.toLowerCase();
    const description = skill.description.toLowerCase();
    let score = 0;
    for (const term of terms) {
      if (name.includes(term)) score += 3;
      if (description.includes(term)) score += 2;
    }
    if (score > 0) scored.push({ skill, score });
  }
  scored.sort((a, b) => b.score - a.score || a.skill.name.localeCompare(b.skill.name));
  return scored.slice(0, limit).map(({ skill, score }) => ({
    name: skill.name,
    plugin: skill.plugin,
    description: skill.description,
    score,
  }));
}
