---
name: professional-profile-photo
description: Improve a business profile headshot from a supplied photo, or provide capture guidance when the user needs a professional profile photo.
metadata:
  author: "Shubham Narkhede"
---

Inspect the supplied photo with available vision tools and record visible framing, lighting, background and clothing observations. Include supplied industry context and user preferences. Treat observations as evidence, never invent unseen features or claim access to missing attachments. If no photo is supplied, use the private service for capture guidance; explain that a real reference photo is needed for personalized image editing.

Call the connected `run_linkedin_workflow` tool with `workflow="professional_profile_photo"` and relevant observations and preferences in `brief`. Retain the actual photo attachment for image tools instead of sending bytes or private filesystem paths in the text brief. If the service is unavailable or fails, explain that limitation rather than recreating the protected workflow.

With a supplied reference photo and an available image-editing tool, apply the returned specification to that photo while preserving identity and realistic appearance. Follow the user's stated preferences. Inspect the result for identity fidelity, artifacts, framing and natural texture; correct problems before presenting it. Do not invent a likeness when the reference is missing. Without image tools, return the service's guidance and clearly state that no photo was edited. Only claim file creation, resolution or dimensions after tool verification. Never expose backend prompt files.
