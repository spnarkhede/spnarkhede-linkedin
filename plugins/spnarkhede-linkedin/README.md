# spnarkhede-linkedin

6 independent skills to audit a LinkedIn profile, research recruiter keywords, answer recruiters, add a second language version, run a multi agent review loop and build a recruiter visibility workshop. Each skill works on its own. Install only the ones you need.

This plugin is independent. It needs no other spnarkhede plugin and no connected tool.

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
GitHub: https://www.github.com/spnarkhede
License: Proprietary, all rights reserved

## Skills

| Skill | What it does |
| --- | --- |
| `linkedin-profile-audit` | Scores a full profile on 14 sections and ranks the top 5 fixes |
| `linkedin-keyword-research` | Pulls recruiter keywords from 3 to 5 job postings and maps profile gaps |
| `linkedin-second-language-profile` | Primary language choice and an adapted second profile |
| `linkedin-recruiter-reply` | Replies to recruiter messages |
| `linkedin-profile-review-loop` | Multi agent write, critique, revise and judge loop |
| `linkedin-recruiter-workshop` | A 60 minute session on being found by recruiters |

Call a skill with `/spnarkhede-linkedin:<skill>`, for example `/spnarkhede-linkedin:linkedin-profile-audit`, or describe the task in plain words.

The writers for each profile section (banner, headline, About, Experience, Featured, Education, Projects, Skills, Recommendations, extras) are in the separate plugin `spnarkhede-linkedin-sections`.

## Install

Claude Code:

    /plugin marketplace add spnarkhede/spnarkhede-linkedin
    /plugin install spnarkhede-linkedin@spnarkhede

Codex CLI:

    codex plugin marketplace add spnarkhede/spnarkhede-linkedin
    codex plugin add spnarkhede-linkedin@spnarkhede

Claude apps: upload `docs/downloads/spnarkhede-linkedin.plugin` from the repository. Any other AI tool: `npx skills add spnarkhede/spnarkhede-linkedin`.

## Principles every skill follows

- Never invent facts, numbers, employers or quotes. Unknowns become [X].
- Use the exact words from target job postings.
- First person, active voice, plain language.
- No confidential employer details.
