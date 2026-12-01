# spnarkhede-linkedin-master

32 independent LinkedIn skills for headlines, About, experience, banners, photos, posts, comments, replies, outreach and personal branding. Each skill lives in its own folder under `skills/<name>/SKILL.md`, with an `agents/openai.yaml` file for tools that read it.

Author: Shubham Narkhede  
Website: https://www.shubhamnarkhede.com  
License: MIT. See LICENSE.

## No connected tool needed

Every skill is self-contained. The instructions are in each `SKILL.md`, so the plugin works in any AI tool that reads skills, with no connector and no account. The five grouped skills (`linkedin-authority`, `content-marketing`, `personal-branding`, `sales-lead-generation`, `get-started`) hold several modes. Each mode is a `## Mode:` section inside the skill.

If you want one tool that serves these skills over the Model Context Protocol, including the `run_linkedin_workflow` tool, use the private hosted MCP server from the repository `spnarkhede/spnarkhede-linkedin-mcp`.

## Install

Claude Code:

    /plugin marketplace add spnarkhede/spnarkhede-linkedin
    /plugin install spnarkhede-linkedin-master@spnarkhede

Codex CLI:

    codex plugin marketplace add spnarkhede/spnarkhede-linkedin
    codex plugin add spnarkhede-linkedin-master@spnarkhede

Claude apps: upload `docs/downloads/spnarkhede-linkedin-master.plugin` from the repository.

Call a skill with `/spnarkhede-linkedin-master:<skill>`, for example `/spnarkhede-linkedin-master:attention-grabbing-headline`, or describe the task in plain words.

## The 32 skills

| Group | Skills |
| --- | --- |
| Start and audit | `get-started`, `linkedin-profile-optimizer`, `linkedin-authority`, `brutal-reality-check` |
| Headline, About, Experience | `attention-grabbing-headline`, `linkedin-about-four-paragraphs`, `magnetic-about-section`, `impact-experience-section`, `skills-that-get-you-found` |
| Banner and photos | `linkedin-banner`, `linkedin-banner-style-2`, `professional-profile-photo`, `linkedin-photo-woman`, `corporate-headshot-woman`, `founder-portrait-woman`, `modern-workspace-woman` |
| Posts and content | `linkedin-post-writer`, `content-marketing`, `linkedin-content-planner`, `linkedin-hook-extractor`, `linkedin-repurposer`, `linkedin-humanizer`, `linkedin-interviewer`, `resume-linkedin-post-generator` |
| Comments and replies | `linkedin-comment-drafter`, `linkedin-reply-handler`, `linkedin-thread-monitor`, `linkedin-engager-analytics` |
| Branding, sales and resume | `personal-branding`, `sales-lead-generation`, `linkedin-employee-advocacy`, `one-page-ats-resume` |
