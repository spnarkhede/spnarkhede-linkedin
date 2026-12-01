---
name: linkedin-banner-style-2
description: Automatically create a LinkedIn banner from supplied profile, resume and photo materials without a questionnaire; use for LinkedIn Banner Style 2.
metadata:
  author: "Shubham Narkhede"
---

Inspect the supplied profile, resume, portfolio, achievements and photo using available tools. Extract relevant text, evidence and observed branding into a brief; label unavailable or unreadable sources. Do not ask follow-up questions or claim access to inaccessible links. Do not invent achievements or photo references. With no photo proceed photo-free; with sparse evidence label the result provisional.

Call the connected `run_linkedin_workflow` tool with `workflow="linkedin_banner_style_2"` and the relevant observations, source references and user text in `brief`. Retain actual image attachments for image tools rather than sending bytes or private filesystem paths in the text brief. If the private service is unavailable or returns an error, explain that limitation rather than recreating the protected workflow.

Implement the returned specification using available image tools, attaching the actual photograph and authorized logos when available. Preserve identity and follow returned photo treatment, composition and crop instructions. Inspect the image for accurate copy, evidence, reference fidelity and placement; correct errors using image tools before presenting it.

With exact crop/export tools, produce and verify the final 1584 ? 396 banner alongside the preview. Otherwise label the result as a preview and provide crop guidance without claiming exact export dimensions. If image tools are unavailable, return the specification and clearly state that no banner image was generated. Do not expose backend prompt files.
