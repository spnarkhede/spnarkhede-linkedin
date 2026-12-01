# spnarkhede LinkedIn MCP server

A Model Context Protocol server that serves all four spnarkhede LinkedIn plugins and their 77 skills to any MCP client: Claude, Codex, GitHub Copilot, Gemini CLI, Cursor, Windsurf and others.

It also provides the `run_linkedin_workflow` tool and maps all 27 workflows (plus 14 modes of the grouped skills) to the skills in `plugins/spnarkhede-linkedin-master`.

The server does not call a language model and has no outside dependencies at run time. It returns instructions, and your AI tool carries them out.

## Run it

Requires Node.js 18 or newer.

```
cd mcp-server
npm install
npm start            # stdio, for local clients
npm run start:http   # streamable HTTP at http://127.0.0.1:3333/mcp
```

The server reads the skills from the `plugins/` folder of this repository. Set `LINKEDIN_SKILLS_ROOT` to the repository folder if you run the server from somewhere else.

## Connect a client

Use the absolute path to `src/index.js`.

Claude Code:

```
claude mcp add spnarkhede-linkedin -- node /path/to/spnarkhede-linkedin/mcp-server/src/index.js
```

Claude Desktop, Cursor, Windsurf and Gemini CLI (`mcpServers` JSON):

```json
{
  "mcpServers": {
    "spnarkhede-linkedin": {
      "command": "node",
      "args": ["/path/to/spnarkhede-linkedin/mcp-server/src/index.js"]
    }
  }
}
```

Codex (`~/.codex/config.toml`):

```toml
[mcp_servers.spnarkhede-linkedin]
command = "node"
args = ["/path/to/spnarkhede-linkedin/mcp-server/src/index.js"]
```

VS Code and GitHub Copilot (`.vscode/mcp.json`):

```json
{
  "servers": {
    "spnarkhede-linkedin": {
      "type": "stdio",
      "command": "node",
      "args": ["/path/to/spnarkhede-linkedin/mcp-server/src/index.js"]
    }
  }
}
```

For a remote HTTP client, point it at `https://your-host/mcp` and send `Authorization: Bearer <token>`.

## Tools

| Tool | Purpose |
| --- | --- |
| `run_linkedin_workflow` | Takes `workflow` (one of 41 ids) and `brief`. Returns the instructions of that workflow plus your brief. |
| `list_linkedin_workflows` | Lists the ids and the skill each one maps to. |
| `list_plugins` | Lists the four plugins with versions and skill counts. |
| `list_skills` | Lists skills, optionally for one plugin. |
| `search_skills` | Finds skills by words in their names and descriptions. |
| `get_skill` | Returns one full skill. Not available in protected mode. |

Resources: every skill at `skill://<plugin>/<skill>` (not in protected mode).
Prompts: one per skill, with an optional `brief` argument (not in protected mode).

## The 27 workflows

`brutal_reality_check`, `impact_experience_section`, `corporate_headshot_woman`, `founder_portrait_woman`, `linkedin_banner_style_2`, `attention_grabbing_headline`, `linkedin_reply_handler`, `linkedin_engager_analytics`, `linkedin_repurposer`, `linkedin_profile_optimizer`, `linkedin_photo_woman`, `linkedin_content_planner`, `linkedin_comment_drafter`, `linkedin_banner`, `linkedin_about_four_paragraphs`, `linkedin_post_writer`, `skills_that_get_you_found`, `linkedin_employee_advocacy`, `one_page_ats_resume`, `magnetic_about_section`, `linkedin_interviewer`, `professional_profile_photo`, `linkedin_hook_extractor`, `linkedin_thread_monitor`, `modern_workspace_woman`, `linkedin_humanizer`, `resume_linkedin_post_generator`.

Each id maps to the skill with the same name, with underscores written as hyphens.

The 14 mode ids select one `## Mode:` section of a grouped skill:

| Skill | Mode ids |
| --- | --- |
| `linkedin-authority` | `profile_audit`, `headline_optimizer`, `about_rewriter`, `banner_strategy`, `infographic_generator` |
| `content-marketing` | `viral_post_generator`, `storytelling_framework`, `content_calendar` |
| `personal-branding` | `brand_positioning`, `authority_strategy`, `content_pillars` |
| `sales-lead-generation` | `lead_magnet_creator`, `offer_architect`, `outreach_strategy` |

The map lives in `src/workflows.js`, and a test checks that every id resolves.

## Settings

| Variable | Default | Meaning |
| --- | --- | --- |
| `LINKEDIN_SKILLS_ROOT` | the repository folder | Folder that contains `plugins/` |
| `PRIVATE_PROMPTS_DIR` | none | Folder of private skill files that replace the public text |
| `PROTECTED` | off | `1` turns on protected mode |
| `MCP_AUTH_TOKEN` | none | Bearer token for HTTP. Required when `HOST` is not loopback |
| `HOST`, `PORT` | `127.0.0.1`, `3333` | HTTP listen address |
| `ALLOWED_ORIGINS` | none | Comma separated browser origins allowed to call `/mcp` |
| `RATE_LIMIT` | `60` | Requests per minute per caller. `0` turns it off |
| `MAX_BRIEF_CHARS` | `20000` | Longest accepted brief |

HTTP safeguards: bearer token with a constant time check, refusal to listen on a public address without a token, origin check, 1 MB body limit, per caller rate limit, and no session state. Audit lines are JSON on stderr and record the tool and the brief length, never the brief text.

## Protecting your prompts

Be clear about what is possible.

- The skills in this repository are published under the MIT License. Anyone can read and reuse them. Nothing in the server changes that.
- Instructions that reach a model can be extracted from the model by a determined user. No server can prevent this.

What you can do is keep the valuable text out of the public repository and serve it from your own server:

1. Create a folder outside the repository, or `private-prompts/` inside it. That folder name is in `.gitignore`.
2. Put one file per skill in it, named `<skill-name>.md`, for example `linkedin-banner.md`. The file content replaces the public skill text. Mode workflows use the same file, with `## Mode:` headings.
3. Start the server with `PRIVATE_PROMPTS_DIR=/path/to/folder PROTECTED=1`.
4. Host it over HTTP with `MCP_AUTH_TOKEN` set, so only people you give the token to can use it.

Protected mode removes `get_skill`, the resources and the prompts, so nobody can download a raw skill file. The text is only returned inside `run_linkedin_workflow` results, and only with the token. The public repository then holds only the placeholder skills.

## Tests

```
npm test
```

The tests start the real server over stdio and HTTP, call every workflow id, and check protected mode, the private overlay, the token check and the rate limiter.

## License

MIT License. Copyright (c) 2026 Shubham Narkhede. See [LICENSE](LICENSE). Website: https://www.shubhamnarkhede.com. Project: https://ai-skills.shubhamnarkhede.com and https://github.com/spnarkhede/spnarkhede-linkedin.
