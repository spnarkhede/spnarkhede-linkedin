<p align="center"><img src="docs/icon.png" width="96" alt="spnarkhede-LinkedIn icon"></p>

# spnarkhede-LinkedIn

Four independent plugins with 77 skills for LinkedIn: audits, every profile section, recruiter replies, content, outreach, photos and more. Each plugin installs on its own and needs no other plugin. They run in Claude, Codex, GitHub Copilot, Gemini CLI and any agent that reads `SKILL.md` files.

Author: Shubham Narkhede · Website: [www.shubhamnarkhede.com](https://www.shubhamnarkhede.com) · GitHub: [github.com/spnarkhede](https://www.github.com/spnarkhede) · License: MIT

Works on every paid Claude plan (Pro, Max, Team, Enterprise) in claude.ai, the desktop app, Cowork and Claude Code. See [Install on other AI platforms](#install-on-other-ai-platforms) for Codex, Copilot, Gemini, Cursor, ChatGPT and more.

## Plugins and skills

Call a skill by typing `/` in Claude, as `/<plugin>:<skill>`, or just describe the task and the agent picks the right one. The lists below are generated from the plugin folders, so they always match the code.

<!-- PLUGINS:START -->
### spnarkhede-linkedin

6 skills to audit a LinkedIn profile, research recruiter keywords, answer recruiters, run a multi agent review loop, add a second language and build a recruiter visibility workshop. (6 skills, version 2.0.0)

- Claude Code: `/plugin install spnarkhede-linkedin@spnarkhede`
- Codex CLI: `codex plugin add spnarkhede-linkedin@spnarkhede`
- Download: [spnarkhede-linkedin.plugin](docs/downloads/spnarkhede-linkedin.plugin) · Details: [plugins/spnarkhede-linkedin/README.md](plugins/spnarkhede-linkedin/README.md)

| Skill | What it does |
| --- | --- |
| `linkedin-keyword-research` | Extracts the job titles, skills, domain terms and certifications recruiters search for from... |
| `linkedin-profile-audit` | Audits a full LinkedIn profile against a 14 section checklist and returns a scored report... |
| `linkedin-profile-review-loop` | Runs a multi agent loop on any LinkedIn profile section: a Strategist, a Writer, a Recruiter... |
| `linkedin-recruiter-reply` | Drafts a reply to a recruiter message on LinkedIn: interested, not now, or not a fit, with... |
| `linkedin-recruiter-workshop` | Builds a 60 minute interactive session on being found by recruiters: Standard vs Recruiter... |
| `linkedin-second-language-profile` | Decides the primary LinkedIn profile language and creates a second language version, for... |

### spnarkhede-linkedin-architect

Evidence-led LinkedIn profile audit in one guided run: intake, six-dimension scoring, a written audit with five priority fixes, evidence validation and a 1080 x 1350 audit infographic. (1 skills, version 1.1.0)

- Claude Code: `/plugin install spnarkhede-linkedin-architect@spnarkhede`
- Codex CLI: `codex plugin add spnarkhede-linkedin-architect@spnarkhede`
- Download: [spnarkhede-linkedin-architect.plugin](docs/downloads/spnarkhede-linkedin-architect.plugin) · Details: [plugins/spnarkhede-linkedin-architect/README.md](plugins/spnarkhede-linkedin-architect/README.md)
- Slash commands: `/spnarkhede-linkedin-architect:about`, `/spnarkhede-linkedin-architect:audit`, `/spnarkhede-linkedin-architect:evidence`, `/spnarkhede-linkedin-architect:experience`, `/spnarkhede-linkedin-architect:headline`, `/spnarkhede-linkedin-architect:infographic`

| Skill | What it does |
| --- | --- |
| `spnarkhede-linkedin-architect` | Runs a guided, evidence-led audit of a LinkedIn profile from a PDF export and screenshot:... |

### spnarkhede-linkedin-master

32 LinkedIn skills for headlines, About, experience, banners, photos, posts, comments, replies, outreach and branding. Each skill is self-contained and needs no connected tool. (32 skills, version 1.1.0)

- Claude Code: `/plugin install spnarkhede-linkedin-master@spnarkhede`
- Codex CLI: `codex plugin add spnarkhede-linkedin-master@spnarkhede`
- Download: [spnarkhede-linkedin-master.plugin](docs/downloads/spnarkhede-linkedin-master.plugin) · Details: [plugins/spnarkhede-linkedin-master/README.md](plugins/spnarkhede-linkedin-master/README.md)

| Skill | What it does |
| --- | --- |
| `attention-grabbing-headline` | Write five recruiter-focused LinkedIn headlines from a resume and target role, each under... |
| `brutal-reality-check` | Roast an uploaded LinkedIn profile screenshot with a direct audit and visual annotations... |
| `content-marketing` | Draft LinkedIn posts, turn professional experiences into stories, or plan a publishing calendar |
| `corporate-headshot-woman` | Create a studio corporate headshot of a woman with business attire and a neutral background |
| `founder-portrait-woman` | Create a startup-office portrait of a woman with a laptop, coffee and a relaxed professional... |
| `get-started` | Introduce SN LinkedIn Profile Optimizer and help the user select a profile, branding,... |
| `impact-experience-section` | Rewrite LinkedIn experience for a job title and company as concise, evidence-based... |
| `linkedin-about-four-paragraphs` | Write a concise LinkedIn About section as four mini paragraphs covering introduction,... |
| `linkedin-authority` | Audit and score a LinkedIn profile, turn it into a landing page, rewrite its headline or... |
| `linkedin-banner` | Create a customized LinkedIn profile banner when the user requests a banner design using... |
| `linkedin-banner-style-2` | Automatically create a LinkedIn banner from supplied profile, resume and photo materials... |
| `linkedin-comment-drafter` | Draft comments and reshare commentary from supplied post text |
| `linkedin-content-planner` | Plan a week or month of LinkedIn content from goals, audience and pillars |
| `linkedin-employee-advocacy` | Plan a team employee advocacy program, governance and reporting |
| `linkedin-engager-analytics` | Segment a supplied LinkedIn engager roster by audience fit |
| `linkedin-hook-extractor` | Analyze a supplied post hook and extract a reusable formula |
| `linkedin-humanizer` | Rewrite or audit LinkedIn text, or derive a voice profile from samples |
| `linkedin-interviewer` | Interview the user for evidence, stories and post ideas |
| `linkedin-photo-woman` | Create a natural business-casual LinkedIn headshot of a woman against a clean background |
| `linkedin-post-writer` | Draft new LinkedIn posts from supplied ideas, audience and evidence |
| `linkedin-profile-optimizer` | Audit and rewrite a supplied LinkedIn profile across its sections |
| `linkedin-reply-handler` | Draft replies to supplied comments or a supplied thread |
| `linkedin-repurposer` | Adapt supplied articles, transcripts or social content into a LinkedIn post |
| `linkedin-thread-monitor` | Review a supplied comment/thread snapshot for follow-up opportunities |
| `magnetic-about-section` | Write a 200 to 250 word LinkedIn About section from a resume or existing About, with a hook,... |
| `modern-workspace-woman` | Create a professional portrait of a woman at a modern desk with natural light |
| `one-page-ats-resume` | Create raw LaTeX for a one-page, ATS-friendly resume from a supplied resume or LinkedIn... |
| `personal-branding` | Define professional positioning, build an authority roadmap, or choose content pillars for a... |
| `professional-profile-photo` | Improve a business profile headshot from a supplied photo, or provide capture guidance when... |
| `resume-linkedin-post-generator` | Generate 30 evidence-based LinkedIn posts from a resume, six in each of five categories,... |
| `sales-lead-generation` | Design lead magnets and offers, and draft personalised LinkedIn outreach |
| `skills-that-get-you-found` | Suggest 15 hard skills, five soft skills and relevant tools for a target role,... |

### spnarkhede-linkedin-sections

38 skills for every LinkedIn profile section and the work around it: 10 section writers plus 28 skills for audits, visuals, resumes, content, outreach, ads and SEO. (38 skills, version 1.0.0)

- Claude Code: `/plugin install spnarkhede-linkedin-sections@spnarkhede`
- Codex CLI: `codex plugin add spnarkhede-linkedin-sections@spnarkhede`
- Download: [spnarkhede-linkedin-sections.plugin](docs/downloads/spnarkhede-linkedin-sections.plugin) · Details: [plugins/spnarkhede-linkedin-sections/README.md](plugins/spnarkhede-linkedin-sections/README.md)

| Skill | What it does |
| --- | --- |
| `interview-preparation-system` | Prepares any candidate for interviews from their own tailored resume, with bullet, project,... |
| `job-search-strategy` | Builds a complete job search system for any professional, with target companies, a daily... |
| `linkedin-about-section-builder` | Audits and rewrites the LinkedIn About section for any profile using story, PAS, AIDA, three... |
| `linkedin-ads-optimization-and-management` | Finds wasted spend, winners to scale, delivery problems, pacing gaps and targeting issues in... |
| `linkedin-ads-reporting-and-audit` | Reports and audits LinkedIn Ads for any advertiser through any connected ads data tool,... |
| `linkedin-analytics-and-performance` | Analyses LinkedIn content analytics exports or recent posts for any account, builds a... |
| `linkedin-audit-visual-reports` | Turns a finished LinkedIn profile audit into visual deliverables, an annotated audit... |
| `linkedin-banner-design` | Designs LinkedIn background banners for any profession, guided or fully automatic, with safe... |
| `linkedin-career-and-network-intelligence` | Analyses a LinkedIn data export to report profile strength scores, network health, change... |
| `linkedin-carousels-and-post-graphics` | Plans and builds LinkedIn carousels, hand drawn style infographics, Featured tiles, article... |
| `linkedin-complete-profile-rebuild` | Rebuilds an entire LinkedIn profile in one pass for any role or goal, from voice and... |
| `linkedin-content-strategy-and-ideas` | Builds a LinkedIn content strategy and idea pipeline for any professional or niche, with... |
| `linkedin-experience-section-builder` | Rewrites LinkedIn Experience entries for any role with impact bullets, XYZ and ARCTIC... |
| `linkedin-featured-skills-and-extras` | Plans the LinkedIn Featured section, Skills, endorsements, recommendations, calls to action,... |
| `linkedin-headline-builder` | Writes and audits LinkedIn headlines for any role, industry or goal, with recruiter search,... |
| `linkedin-headshot-and-profile-photo` | Reviews and plans professional headshots for LinkedIn and company sites from the user's own... |
| `linkedin-inbox-and-replies` | Triages a LinkedIn inbox for any user through a connected messaging tool or pasted... |
| `linkedin-infographic-production-pipeline` | Runs a full studio grade pipeline for static or animated LinkedIn infographics, from... |
| `linkedin-keyword-and-recruiter-search` | Finds the exact titles, skills and keywords recruiters and clients search for, from job... |
| `linkedin-post-writing` | Writes publish ready LinkedIn posts for any voice and niche, with three format variants,... |
| `linkedin-profile-audit-and-scoring` | Audits any LinkedIn profile from a PDF export, screenshots or pasted text, scores it, roasts... |
| `linkedin-prospecting-and-outreach` | Runs safe, personalised LinkedIn outreach for any business or job seeker, from ICP... |
| `linkedin-publishing-and-scheduling` | Checks, schedules, publishes and manages LinkedIn posts safely for any account through any... |
| `prompt-optimization-and-model-choice` | Turns rough requests or brain dumps into precise, structured prompts for any AI tool,... |
| `resume-audit-and-rewrite` | Audits and rewrites a resume for any job title, seniority, industry and region with eight... |
| `resume-tailoring-engine` | A staged engine that tailors a resume to one job description for any candidate, with truth... |
| `section-about` | Writes a LinkedIn About section in first person with a hook in the first 300 characters,... |
| `section-banner` | Designs a LinkedIn background banner at 1584 x 396 px with a value line placed clear of the... |
| `section-education` | Writes LinkedIn Education entries with full degree names, focus areas, thesis and activities |
| `section-experience` | Rewrites LinkedIn Experience entries with a context line and action verb bullets that end in... |
| `section-extras` | Completes LinkedIn extra sections and settings: languages, certifications, volunteer work,... |
| `section-featured` | Picks and titles 3 to 5 LinkedIn Featured items that prove the profile claims |
| `section-headline` | Writes a LinkedIn headline of up to 220 characters that matches what recruiters type into search |
| `section-projects` | Writes LinkedIn Projects entries that answer what it does, your role, the stack and the result |
| `section-recommendations` | Plans LinkedIn recommendations: who to ask, a personal request message, and editable sample... |
| `section-skills` | Builds the LinkedIn Skills section: top 3 pinned skills that cover every target role, 30 to... |
| `seo-and-ai-search-visibility` | Improves search and AI answer visibility for any personal brand or business website and its... |
| `tailored-cover-letters` | Writes evidence based cover letters for any candidate, role, company and country, with a fit... |
<!-- PLUGINS:END -->

## Install

### Option 1: Download the file (no GitHub account needed)

1. Download a plugin file, for example [spnarkhede-linkedin.plugin](https://github.com/spnarkhede/spnarkhede-linkedin/releases/latest/download/spnarkhede-linkedin.plugin), from the plugin list above or from [shubhamnarkhede.com](https://www.shubhamnarkhede.com).
2. In claude.ai or the Claude desktop app, open **Customize > Plugins > Add > Upload plugin**.
3. Select the file. Its skills appear in your account, in chat, Cowork and Claude Code.

### Option 2: Add the marketplace (gets updates)

1. Open **Customize > Plugins**, click **+**, then **Add marketplace**.
2. Enter `spnarkhede/spnarkhede-linkedin`.
3. Install any of the four plugins.

### Option 3: Claude Code

```
/plugin marketplace add spnarkhede/spnarkhede-linkedin
/plugin install spnarkhede-linkedin@spnarkhede
```

Replace `spnarkhede-linkedin` with any plugin name from the list above. Or clone the repo and open the folder in Claude Code. The skills in `.claude/skills/` activate with no plugin install.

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

`spnarkhede` after the `@` is the marketplace name. Replace `spnarkhede-linkedin` with any plugin name. To test a local clone, run `codex plugin marketplace add .` from the repo folder. Then ask "Audit my LinkedIn profile" and check that Codex loads a `linkedin-*` skill.

### GitHub Copilot (VS Code and CLI)

1. Clone the repo and open the folder in VS Code, or copy the `.github/skills/` folder into your own project.
2. Open Copilot Chat in agent mode. Copilot finds the skills in `.github/skills/<name>/SKILL.md` and loads the one that matches your request.
3. To use the skills in every project, copy the skill folders into your personal skills folder (`~/.copilot/skills/`).

The skills of `spnarkhede-linkedin` and `spnarkhede-linkedin-sections` are copied into `.github/skills/`. The other two plugins install from the marketplace or the `.plugin` file. Check the current Copilot documentation if your version does not pick up skills, because agent skills support depends on the Copilot version and settings. The file [.github/copilot-instructions.md](.github/copilot-instructions.md) already points Copilot at the skills.

### Gemini CLI

```
gemini extensions install https://github.com/spnarkhede/spnarkhede-linkedin
```

The extension is defined by [gemini-extension.json](gemini-extension.json) and loads [GEMINI.md](GEMINI.md), which sends Gemini to the matching `skills/<name>/SKILL.md`. Update later with `gemini extensions update spnarkhede-linkedin`.

### Any SKILL.md aware agent

```
npx skills add spnarkhede/spnarkhede-linkedin
```

The `skills` CLI lists the skills and lets you choose which agent to install them for. Add `--list` to preview without installing.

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

1. Download a bundle: [all-spnarkhede-linkedin.md](docs/prompts/all-spnarkhede-linkedin.md) or [all-spnarkhede-linkedin-sections.md](docs/prompts/all-spnarkhede-linkedin-sections.md). Or take a single skill from [docs/prompts/](docs/prompts).
2. **Quick use:** paste one skill file into a new chat, then paste your profile text.
3. **Reusable:** create a Custom GPT (ChatGPT) or a Gem (Gemini) and upload a bundle as its knowledge file or instructions. Instruction fields have a length limit, so use a single skill file there if the bundle does not fit.
4. Also works as a Claude Project: add the file to the project knowledge.

### MCP server (all plugins in one place)

The [mcp-server](mcp-server/README.md) folder holds a Node.js MCP server that serves all four plugins and every skill to any MCP client, and provides the `run_linkedin_workflow` tool for the 27 master workflows.

```
cd mcp-server
npm install
npm start
```

Client settings for Claude, Codex, Copilot, Gemini and Cursor are in [mcp-server/README.md](mcp-server/README.md). To keep your own prompts private, the server can read them from a folder outside the repository and run in protected mode. Note that text published in this MIT licensed repository is public by design.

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
plugins/                            the four independent plugins, each with its own manifests, README and skills
skills/, .claude/skills/, .github/skills/   generated copies of the skills of two plugins
gemini-extension.json, GEMINI.md    Gemini CLI extension
ROUTER.md, references/              router and shared principles for non plugin agents
scripts/                            sync, build and check scripts (see AGENTS.md)
mcp-server/                         MCP server for all plugins and the run_linkedin_workflow tool
docs/                               website (GitHub Pages): landing page, checklist, privacy, GDPR, license, prompts
```

## License

MIT License. Copyright (c) 2026 Shubham Narkhede ([www.shubhamnarkhede.com](https://www.shubhamnarkhede.com), [ai-skills.shubhamnarkhede.com](https://ai-skills.shubhamnarkhede.com), [github.com/spnarkhede/spnarkhede-linkedin](https://github.com/spnarkhede/spnarkhede-linkedin)).

You may use, copy, modify, merge, publish, distribute, sublicense and sell the plugins and skills, including commercially, as long as the copyright and license notice stays in every copy. They are provided as is, without warranty. Full terms in [LICENSE](LICENSE).
