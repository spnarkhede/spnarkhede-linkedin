// Maps each run_linkedin_workflow ID to a skill folder in plugins/spnarkhede-linkedin-master.
// Whole-skill workflows use the full skill body. Mode workflows use one "## Mode:" section.

export const MASTER_PLUGIN = "spnarkhede-linkedin-master";

const WHOLE_SKILL_IDS = [
  "brutal_reality_check",
  "impact_experience_section",
  "corporate_headshot_woman",
  "founder_portrait_woman",
  "linkedin_banner_style_2",
  "attention_grabbing_headline",
  "linkedin_reply_handler",
  "linkedin_engager_analytics",
  "linkedin_repurposer",
  "linkedin_profile_optimizer",
  "linkedin_photo_woman",
  "linkedin_content_planner",
  "linkedin_comment_drafter",
  "linkedin_banner",
  "linkedin_about_four_paragraphs",
  "linkedin_post_writer",
  "skills_that_get_you_found",
  "linkedin_employee_advocacy",
  "one_page_ats_resume",
  "magnetic_about_section",
  "linkedin_interviewer",
  "professional_profile_photo",
  "linkedin_hook_extractor",
  "linkedin_thread_monitor",
  "modern_workspace_woman",
  "linkedin_humanizer",
  "resume_linkedin_post_generator",
];

const MODES = {
  "linkedin-authority": [
    "profile_audit",
    "headline_optimizer",
    "about_rewriter",
    "banner_strategy",
    "infographic_generator",
  ],
  "content-marketing": [
    "viral_post_generator",
    "storytelling_framework",
    "content_calendar",
  ],
  "personal-branding": [
    "brand_positioning",
    "authority_strategy",
    "content_pillars",
  ],
  "sales-lead-generation": [
    "lead_magnet_creator",
    "offer_architect",
    "outreach_strategy",
  ],
};

/** @type {Map<string, {id: string, skill: string, mode: string | null}>} */
export const WORKFLOWS = new Map();

for (const id of WHOLE_SKILL_IDS) {
  WORKFLOWS.set(id, { id, skill: id.replaceAll("_", "-"), mode: null });
}
for (const [skill, modes] of Object.entries(MODES)) {
  for (const mode of modes) WORKFLOWS.set(mode, { id: mode, skill, mode });
}

export const WORKFLOW_IDS = [...WORKFLOWS.keys()];
export const WHOLE_SKILL_COUNT = WHOLE_SKILL_IDS.length;
