# spnarkhede-linkedin-master

32 independent LinkedIn skills for headlines, About, experience, banners, photos, posts, comments, replies, outreach and personal branding. Each skill lives in its own folder under `skills/<name>/SKILL.md`, with an `agents/openai.yaml` file for tools that read it.

Author: Shubham Narkhede  
Website: https://www.shubhamnarkhede.com  
License: Proprietary, all rights reserved. See LICENSE.

## Requirement: the run_linkedin_workflow tool

Every skill in this plugin calls a connected tool named `run_linkedin_workflow` and passes it a workflow name and a brief. That tool is a separate service that is not part of this repository. If it is not connected in your AI tool, the skills say that the private service is unavailable and do not recreate its output. Check that the tool is connected before you rely on this plugin. The other spnarkhede plugins need no connected tool.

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
