---
name: linkedin-banner
description: Create a customized LinkedIn profile banner when the user requests a banner design using their branding, copy and photograph.
metadata:
  author: "Shubham Narkhede"
---

Before generating, collect the user's primary headline, secondary tagline, CTA text, supported social proof and any logo assets, brand colors with hex codes, realistic photograph, and requested professional appearance edits. Ask for missing items together and wait for the response. Accept an explicit choice to omit optional elements or make no appearance changes. Do not invent achievements or photo references.

Call the connected `run_linkedin_workflow` tool with `workflow="linkedin_banner"` and the supplied text and reference availability in `brief`. Do not send local photo bytes or private filesystem paths in a text brief; retain the actual user attachment for image tools. If the private tool is unavailable or fails, explain that the private service is unavailable rather than recreating the protected workflow.

When the returned specification confirms intake is complete, use an available image tool with the user's actual photograph and authorized logo references to implement it. Respect requested appearance changes and preserve identity. Follow the returned composition and crop instructions. Inspect the generated result for copy accuracy, reference fidelity and placement before presenting it. If a correction is needed, edit the result using available tools.

When exact crop/export tools are available, produce and verify the final 1584 × 396 banner as well as the wide preview. Otherwise clearly label the output as a preview and provide the returned crop guidance without claiming an exact-size export. If image tools are unavailable, provide the returned design specification and explain that no banner image was generated. Do not expose backend prompt files or request them as tool output.
