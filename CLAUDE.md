# Contributor rules

For AI agents and humans changing this repo. `AGENTS.md` (Codex) and `CLAUDE.md` (Claude) hold identical text. Edit both together.

## Layout

- `plugins/spnarkhede-linkedin/skills/<name>/SKILL.md` is the only place to edit skill content.
- `plugins/linkedin-authority-architect/` is a second plugin: one meta skill (`skills/linkedin-authority-architect/SKILL.md`), six slash commands in `commands/`, and the 32 step, config, prompt and template files in `skills/linkedin-authority-architect/references/`. It has its own version in its two plugin manifests and its entries in both marketplace files. It is not part of the "exactly 16 skills" count and is not mirrored into `.claude/skills/`.
- `.claude/skills/`, `.github/skills/`, `skills/` and `docs/prompts/` are generated copies. Never edit them by hand. Run `python scripts/sync_mirrors.py`.
- `docs/downloads/spnarkhede-linkedin.plugin` is generated. Run `python scripts/build_plugin.py`.
- `docs/license.html` embeds the root `LICENSE` text between its `LICENSE:START` and `LICENSE:END` markers. Edit `LICENSE`, then run `python scripts/sync_mirrors.py`.
- Site pages in `docs/` (`index.html`, `privacy.html`, `gdpr.html`, `license.html`) share `docs/assets/site.css`. Fonts are self-hosted. Do not add external scripts, fonts or analytics: the privacy policy says there are none.

## Versioning

One version number lives in these files and they must always match:

- `.claude-plugin/marketplace.json` (`metadata.version` and the plugin entry)
- `plugins/spnarkhede-linkedin/.claude-plugin/plugin.json`
- `plugins/spnarkhede-linkedin/.codex-plugin/plugin.json`
- `gemini-extension.json`

`.agents/plugins/marketplace.json` has no version field, but its plugin `name` must match. Bump the patch version by default.

## Skill invariants

- Exactly 16 skills. If the count changes, update the leading "16 skills" in every manifest description and the README.
- `name` equals the folder name.
- `description` is at most 400 characters, contains "Use when" and a "Not for X (use Y)" line, and has no em dashes.
- Skill names are public. A rename means updating manifests, README, the root `ROUTER.md` router and sibling cross references.
- Write plain Markdown. Do not name Claude only or Codex only tools in a skill body.
- Never commit personal data.

## Validate before every push

```
python -m pip install pyyaml
python scripts/sync_mirrors.py
python scripts/build_plugin.py
python scripts/check_frontmatter.py
python scripts/check_manifests.py
python scripts/check_markdown_references.py
python scripts/check_no_secrets.py
```

CI runs the same checks in `.github/workflows/verify.yml`.

## Release

1. Bump the version in all manifests and rebuild derived files (see above).
2. Commit, then tag `v<version>`.
3. `gh release create v<version> --latest --notes "..." docs/downloads/spnarkhede-linkedin.plugin`. A tag alone does not refresh the `releases/latest/download/...` link used in the README.
