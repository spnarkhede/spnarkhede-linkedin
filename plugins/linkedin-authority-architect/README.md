# LinkedIn Authority Architect plugin

A scored, evidence-led audit of a LinkedIn profile against a stated goal, in one guided run. It reads your LinkedIn PDF export and a screenshot, scores six dimensions out of 100, writes a full audit with five priority fixes, validates every claim against evidence and builds a 1080 x 1350 audit infographic.

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
License: Proprietary, all rights reserved

## Slash commands

| Command | What it does |
| --- | --- |
| `/linkedin-authority-architect:audit` | Full audit, step by step |
| `/linkedin-authority-architect:infographic` | Infographic from a finished audit |
| `/linkedin-authority-architect:headline` | Headline rewrite from the audit |
| `/linkedin-authority-architect:about` | About rewrite from the audit |
| `/linkedin-authority-architect:experience` | Experience rewrites from the audit |
| `/linkedin-authority-architect:evidence` | Evidence register |

The meta skill `linkedin-authority-architect` runs the 16 specialist step files one by one. Their text is in `skills/linkedin-authority-architect/references/`. Tools without slash commands can say "Use the linkedin-authority-architect skill".

## Install

Claude Code:

    /plugin marketplace add spnarkhede/spnarkhede-linkedin
    /plugin install linkedin-authority-architect@spnarkhede

Codex CLI:

    codex plugin marketplace add spnarkhede/spnarkhede-linkedin
    codex plugin add linkedin-authority-architect@spnarkhede

Claude apps: upload `docs/downloads/linkedin-authority-architect.plugin` from the repository.

## Principles

- Never invent facts, numbers, employers or quotes. Unknowns become [X].
- Scores describe the profile as supplied, not after the fixes.
- The written audit and the infographic use the same scores and conclusions.
