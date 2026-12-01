# spnarkhede-linkedin-architect

A scored, evidence-led audit of a LinkedIn profile against a stated goal, in one guided run. It reads your LinkedIn PDF export and a screenshot, scores six dimensions out of 100, writes a full audit with five priority fixes, validates every claim against evidence and builds a 1080 x 1350 audit infographic.

This plugin is independent. It needs no other spnarkhede plugin and no connected tool.

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
License: Proprietary, all rights reserved

## Slash commands

| Command | What it does |
| --- | --- |
| `/spnarkhede-linkedin-architect:audit` | Full audit, step by step |
| `/spnarkhede-linkedin-architect:infographic` | Infographic from a finished audit |
| `/spnarkhede-linkedin-architect:headline` | Headline rewrite from the audit |
| `/spnarkhede-linkedin-architect:about` | About rewrite from the audit |
| `/spnarkhede-linkedin-architect:experience` | Experience rewrites from the audit |
| `/spnarkhede-linkedin-architect:evidence` | Evidence register |

The meta skill `spnarkhede-linkedin-architect` runs the 16 specialist step files one by one. Their text is in `skills/spnarkhede-linkedin-architect/references/`. Tools without slash commands can say "Use the spnarkhede-linkedin-architect skill".

## Install

Claude Code:

    /plugin marketplace add spnarkhede/spnarkhede-linkedin
    /plugin install spnarkhede-linkedin-architect@spnarkhede

Codex CLI:

    codex plugin marketplace add spnarkhede/spnarkhede-linkedin
    codex plugin add spnarkhede-linkedin-architect@spnarkhede

Claude apps: upload `docs/downloads/spnarkhede-linkedin-architect.plugin` from the repository.

Any other AI tool: `npx skills add spnarkhede/spnarkhede-linkedin`, or paste `skills/spnarkhede-linkedin-architect/SKILL.md` and the files it names.

## Principles

- Never invent facts, numbers, employers or quotes. Unknowns become [X].
- Scores describe the profile as supplied, not after the fixes.
- The written audit and the infographic use the same scores and conclusions.
