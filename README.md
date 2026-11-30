<p align="center"><img src="docs/icon.png" width="96" alt="spnarkhede-LinkedIn icon"></p>

# spnarkhede-LinkedIn

A plugin with 16 skills that audit, write and optimize every section of a LinkedIn profile, find the keywords recruiters search for, answer recruiter messages and run a multi agent review loop. It runs in Claude, Codex, GitHub Copilot, Gemini CLI and any agent that reads `SKILL.md` files.

Author: Shubham Narkhede · Website: [www.shubhamnarkhede.com](https://www.shubhamnarkhede.com) · GitHub: [github.com/spnarkhede](https://www.github.com/spnarkhede) · License: Proprietary, all rights reserved

Works on every paid Claude plan (Pro, Max, Team, Enterprise) in claude.ai, the desktop app, Cowork and Claude Code. See [Runtime compatibility](#runtime-compatibility) for the other tools.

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

### Option 4: Codex CLI

```
codex plugin marketplace add spnarkhede/spnarkhede-linkedin
codex plugin add spnarkhede-linkedin@spnarkhede
```

### Option 5: Any agent that reads SKILL.md

```
npx skills add spnarkhede/spnarkhede-linkedin
```

### Option 6: Clone and open

```
git clone https://github.com/spnarkhede/spnarkhede-linkedin
```

Open the folder in Claude Code and the skills in `.claude/skills/` activate with no plugin install. GitHub Copilot in VS Code reads `.github/skills/` the same way. Gemini CLI can install the folder as an extension with `gemini extensions install https://github.com/spnarkhede/spnarkhede-linkedin`.

### Option 7: Copy and paste (ChatGPT, Gemini web, Copilot Chat)

These tools cannot install a plugin from a repo. Open [docs/prompts/all-skills.md](docs/prompts/all-skills.md), or one file per skill in [docs/prompts/](docs/prompts), and paste it into the chat, a Custom GPT or a Gemini Gem as instructions.

## Runtime compatibility

| Platform | How | Support |
| --- | --- | --- |
| Claude Code, Claude Desktop, claude.ai | Marketplace or `.plugin` upload | Native |
| Codex CLI | `codex plugin marketplace add` | Native |
| Any SKILL.md aware agent | `npx skills add` | Native |
| GitHub Copilot (VS Code, CLI) | `.github/skills/` | Native |
| Gemini CLI | `gemini-extension.json` and `GEMINI.md` | Native |
| Cursor, Cline, Windsurf, Aider | Clone, rules point at `skills/*/SKILL.md` | Manual |
| ChatGPT, Gemini web, Copilot Chat | Paste `docs/prompts/` files | Manual |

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
docs/                               download website (GitHub Pages) and docs/prompts
```

## License

Copyright (c) 2026 Shubham Narkhede. All rights reserved.

This is not open source. You may install the official plugin and use the skills for your own personal, non commercial use. You may not copy, modify, redistribute, sell, or use the content to train AI models. Full terms in [LICENSE](LICENSE). For other uses, contact me via [shubhamnarkhede.com](https://www.shubhamnarkhede.com).
