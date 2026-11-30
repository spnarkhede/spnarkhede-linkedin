<p align="center"><img src="docs/icon.png" width="96" alt="spnarkhede-LinkedIn icon"></p>

# spnarkhede-LinkedIn

A plugin with 16 skills that audit, write and optimize every section of a LinkedIn profile, find the keywords recruiters search for, answer recruiter messages and run a multi agent review loop. It runs in Claude, Codex, GitHub Copilot, Gemini CLI and any agent that reads `SKILL.md` files.

Author: Shubham Narkhede · Website: [www.shubhamnarkhede.com](https://www.shubhamnarkhede.com) · GitHub: [github.com/spnarkhede](https://www.github.com/spnarkhede) · License: Proprietary, all rights reserved

Works on every paid Claude plan (Pro, Max, Team, Enterprise) in claude.ai, the desktop app, Cowork and Claude Code. See [Install on other AI platforms](#install-on-other-ai-platforms) for Codex, Copilot, Gemini, Cursor, ChatGPT and more.

## Skills

Call a skill by typing `/` in Claude, or just describe the task and the agent picks the right one. The `/spnarkhede-linkedin:...` commands below are the Claude form.

| Short name | Command | What it does |
| --- | --- | --- |
| Audit | `/spnarkhede-linkedin:linkedin-profile-audit` | Scores your whole profile on 14 sections and ranks the top 5 fixes |
| Keywords | `/spnarkhede-linkedin:linkedin-keyword-research` | Finds the titles and skills recruiters search for in 3 to 5 job postings |
| Banner | `/spnarkhede-linkedin:linkedin-banner` | Banner text, layout and a ready to upload 1584 x 396 image |
| Headline | `/spnarkhede-linkedin:linkedin-headline` | Three headline options under 220 characters |
| About | `/spnarkhede-linkedin:linkedin-about` | About section with a hook in the first 300 characters |
| Experience | `/spnarkhede-linkedin:linkedin-experience` | Job entries with context lines and result bullets |
| Featured | `/spnarkhede-linkedin:linkedin-featured` | Picks and titles 3 to 5 Featured items |
| Education | `/spnarkhede-linkedin:linkedin-education` | Complete, searchable education entries |
| Projects | `/spnarkhede-linkedin:linkedin-projects` | Project entries: what, your role, stack, result |
| Skills | `/spnarkhede-linkedin:linkedin-skills-section` | Top 3 pinned skills and a grouped list of 30 to 50 |
| Recommendations | `/spnarkhede-linkedin:linkedin-recommendations` | Who to ask, request messages and sample drafts |
| Extras | `/spnarkhede-linkedin:linkedin-additional-sections` | Languages, certifications, Open to Work and settings |
| Second language | `/spnarkhede-linkedin:linkedin-second-language-profile` | Picks your primary language and adapts a second profile |
| Recruiter reply | `/spnarkhede-linkedin:linkedin-recruiter-reply` | Replies to recruiter messages without oversharing |
| Review loop | `/spnarkhede-linkedin:linkedin-profile-review-loop` | Writer, two critics and a judge improve each section to 85/100 |
| Workshop | `/spnarkhede-linkedin:linkedin-recruiter-workshop` | A 60 minute session on being found by recruiters |

## Install

### Option 1: Download the file (no GitHub account needed)

1. Download [spnarkhede-linkedin.plugin](https://github.com/spnarkhede/spnarkhede-linkedin/releases/latest/download/spnarkhede-linkedin.plugin) or get it from [shubhamnarkhede.com](https://www.shubhamnarkhede.com).
2. In claude.ai or the Claude desktop app, open **Customize > Plugins > Add > Upload plugin**.
3. Select the file. The 16 skills appear in your account, in chat, Cowork and Claude Code.

### Option 2: Add the marketplace (gets updates)

1. Open **Customize > Plugins**, click **+**, then **Add marketplace**.
2. Enter `spnarkhede/spnarkhede-linkedin`.
3. Install **spnarkhede-linkedin**.

### Option 3: Claude Code

```
/plugin marketplace add spnarkhede/spnarkhede-linkedin
/plugin install spnarkhede-linkedin@spnarkhede
```

Or clone the repo and open the folder in Claude Code. The skills in `.claude/skills/` activate with no plugin install.

### Option 4: Claude Code, second plugin

The guided audit has its own plugin with slash commands such as `/linkedin-authority-architect:audit`:

```
/plugin install linkedin-authority-architect@spnarkhede
```

For Codex use `codex plugin add linkedin-authority-architect@spnarkhede`. See [its README](plugins/linkedin-authority-architect/README.md).

## Install on other AI platforms

Find your tool in the table, then follow its section below.

| Platform | How | Support |
| --- | --- | --- |
| Claude Code, Claude Desktop, claude.ai | Marketplace or `.plugin` upload (see above) | Native |
| [Codex CLI](#codex-cli) | `codex plugin marketplace add` | Native |
| [GitHub Copilot](#github-copilot-vs-code-and-cli) (VS Code, CLI) | `.github/skills/` | Native |
| [Gemini CLI](#gemini-cli) | `gemini extensions install` | Native |
| [Any SKILL.md aware agent](#any-skillmd-aware-agent) | `npx skills add` | Native |
| [Hermes Agent](#hermes-agent) | Clone into `~/.hermes/skills/` | Native |
| [Cursor, Cline, Windsurf, Aider](#cursor-cline-windsurf-and-aider) | Clone, rules point at the skills | Manual |
| [ChatGPT, Gemini web, Copilot Chat](#chatgpt-gemini-web-and-copilot-chat) | Paste the `docs/prompts/` files | Manual |

Every tool reads the same skill files. Nothing is installed twice and nothing differs between platforms except how the tool finds them.

### Codex CLI

```
codex plugin marketplace add spnarkhede/spnarkhede-linkedin
codex plugin add spnarkhede-linkedin@spnarkhede
```

`spnarkhede` after the `@` is the marketplace name. To test a local clone, run `codex plugin marketplace add .` from the repo folder. Then ask "Audit my LinkedIn profile" and check that Codex loads a `linkedin-*` skill.

### GitHub Copilot (VS Code and CLI)

1. Clone the repo and open the folder in VS Code, or copy the `.github/skills/` folder into your own project.
2. Open Copilot Chat in agent mode. Copilot finds the skills in `.github/skills/<name>/SKILL.md` and loads the one that matches your request.
3. To use the skills in every project, copy the skill folders into your personal skills folder (`~/.copilot/skills/`).

Check the current Copilot documentation if your version does not pick up skills, because agent skills support depends on the Copilot version and settings. The file [.github/copilot-instructions.md](.github/copilot-instructions.md) already points Copilot at the skills.

### Gemini CLI

```
gemini extensions install https://github.com/spnarkhede/spnarkhede-linkedin
```

The extension is defined by [gemini-extension.json](gemini-extension.json) and loads [GEMINI.md](GEMINI.md), which sends Gemini to the matching `skills/<name>/SKILL.md`. Update later with `gemini extensions update spnarkhede-linkedin`.

### Any SKILL.md aware agent

```
npx skills add spnarkhede/spnarkhede-linkedin
```

The `skills` CLI lists the 16 skills and lets you choose which agent to install them for. Add `--list` to preview without installing.

### Hermes Agent

```
git clone https://github.com/spnarkhede/spnarkhede-linkedin ~/.hermes/skills/spnarkhede-linkedin
```

Hermes reads `skills/*/SKILL.md` from the cloned folder.

### Cursor, Cline, Windsurf and Aider

These tools have no plugin format, so you point them at the skill files.

1. Clone the repo, or add it to your workspace.
2. **Cursor:** the rule in [.cursor/rules/linkedin.mdc](.cursor/rules/linkedin.mdc) is picked up automatically when the repo is the workspace.
3. **Cline, Windsurf, Aider and others:** add this line to the tool's rules or system prompt: `For any LinkedIn task, read ROUTER.md, then the matching skills/<name>/SKILL.md, and follow it.`

[AGENTS.md](AGENTS.md) holds the repo rules for tools that read it.

### ChatGPT, Gemini web and Copilot Chat

These tools cannot install a plugin from a repo, so you give them the skill text instead.

1. Download [docs/prompts/all-skills.md](docs/prompts/all-skills.md), or a single skill from [docs/prompts/](docs/prompts).
2. **Quick use:** paste one skill file into a new chat, then paste your profile text.
3. **Reusable:** create a Custom GPT (ChatGPT) or a Gem (Gemini) and upload `all-skills.md` as its knowledge file or instructions. Instruction fields have a length limit, so use a single skill file there if the bundle does not fit.
4. Also works as a Claude Project: add the file to the project knowledge.

## Check that it works

In any tool, send:

> Audit my LinkedIn profile.

The tool should name a `linkedin-*` skill or follow the audit steps, and ask for your profile text. If it answers generically, name the skill directly (for example "use linkedin-profile-audit") or point it at `ROUTER.md`.

## Update

| Install | How to update |
| --- | --- |
| Claude marketplace, Claude Code | Update from the plugin menu, or reinstall |
| Codex CLI | Re-run the two add commands |
| Gemini CLI | `gemini extensions update spnarkhede-linkedin` |
| `npx skills`, clone | Run the command again, or `git pull` |
| Pasted prompts | Download the new files from `docs/prompts/` |

## Quick start

Try one of these in a new chat after installing:

- "Audit my LinkedIn profile" and paste your profile text or PDF export
- "Write my LinkedIn headline for Senior Full Stack Engineer roles in Stuttgart"
- "Here are 5 job postings. Which keywords is my profile missing?"
- "A recruiter sent me this message. Help me reply."

## Principles

Every skill follows the same rules: no invented facts or numbers (unknowns become `[X]`), the exact words from target job postings, first person, plain language, and no confidential employer details.

## Repository layout

```
.claude-plugin/marketplace.json     Claude marketplace listing
.agents/plugins/marketplace.json    Codex marketplace listing
plugins/spnarkhede-linkedin/        the plugin (16 skills, Claude and Codex manifests)
skills/, .claude/skills/, .github/skills/   generated copies of the skills
gemini-extension.json, GEMINI.md    Gemini CLI extension
ROUTER.md, references/              router and shared principles for non plugin agents
scripts/                            sync, build and check scripts (see AGENTS.md)
docs/                               download website (GitHub Pages): landing page, privacy, GDPR, license, prompts
```

## License

Copyright (c) 2026 Shubham Narkhede. All rights reserved.

This is not open source. You may install the official plugin and use the skills for your own personal, non commercial use. You may not copy, modify, redistribute, sell, or use the content to train AI models. Full terms in [LICENSE](LICENSE). For other uses, contact me via [shubhamnarkhede.com](https://www.shubhamnarkhede.com).
