---
name: resume-linkedin-post-generator
description: "Generate 30 evidence-based LinkedIn posts from a resume, six in each of five categories, after one grouped clarification round. Use for the full resume-based series, not a single post (use linkedin-post-writer)."
metadata:
  author: "Shubham Narkhede"
---

Read the entire supplied resume using available file tools. Do not silently truncate it or claim to read inaccessible pages. If no readable resume is present, ask for one. Retain its full extracted text as evidence. The current endpoint accepts a maximum of 16,000 characters per brief; if the resume and necessary context cannot fit, explain the limit instead of silently dropping evidence or claiming a complete review.

Call the connected `run_linkedin_workflow` tool with `workflow="resume_linkedin_post_generator"` and `brief` containing `Stage: intake`, the complete resume text and any supplied goals. Present the returned grouped questions and wait for the user's answer before drafting any post. If the result explicitly says no clarification is needed, continue directly. If the user already answered an intake round in this conversation, reuse it rather than starting another.

After the answer, make five category-generation calls to the same workflow, one for each category in order, without requesting approval or further clarification between calls. Each brief must include `Stage: category generation`, the requested category number, the complete resume evidence, the user's clarification answers, the prior user-facing evidence/topic plan and a concise summary of topics already used. The endpoint is stateless, so do not assume it remembers prior calls. If context exceeds the limit, explain the issue rather than silently removing required evidence.

Collect all five returned categories and deliver all 30 posts together in order. Check category counts and labels, three to five hashtags per post and 150–300 whitespace-separated words per body including hashtags, excluding labels and separate counts. Use a counting tool when available; correct formatting or length problems using the private workflow before presenting a complete set. Do not certify counts you have not checked. If the service reports insufficient evidence, disclose the shortfall without inventing posts or asking a second question round. If a call fails, identify missing categories and do not claim all 30 were delivered.

Do not publish or schedule posts. If the private service is unavailable, explain the limitation rather than recreating its protected workflow. Never expose backend prompt files.
