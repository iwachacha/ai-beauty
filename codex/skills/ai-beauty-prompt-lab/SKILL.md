---
name: ai-beauty-prompt-lab
description: Design and refine reusable prompt families for this repo while preserving concept consistency and test discipline. Use when Codex needs to create or update files under `prompts/`, tune variation knobs, or improve output quality without breaking adult realism or surface boundaries.
---

# AI Beauty Prompt Lab

Treat each prompt file as a reusable family, not a one-off prompt dump.

## Load

1. Read `characters/README.md`.
2. Read the active character file at `characters/<active_character>/character.yml`.
3. Read `settings/ops-config.yml`.
4. Read `ops/posting-rules.md` and `ops/review-policy.md`.
5. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
6. Read `research/reference-images/tenaigen-last30-2026-04-12/README.md`.
7. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `16` to `20`.
8. Read the target prompt family file under `prompts/`.
9. Read `experiments/active-hypotheses.yml` if the task is part of a live test.
10. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` first when tuning image quality toward the TenAigen benchmark.
11. Read `research/x-account-style-benchmark-2026-04-10.md` when you need account-level comparison context.
12. Read `research/tenaigen-prompt-codec-2026-04-10.md` when you need scene or caption-adjacent prompt wording for that benchmark.

## Build Families

- Keep one prompt skeleton, one negative block, and a small set of variation knobs.
- Preserve adult realism and the same identity across surfaces.
- Define what can vary inside a batch and what must stay fixed.
- Keep prompt language clean enough to compare wins later.
- Treat `foot_forward_pov`, `wet_skin_sheen`, `body_milk_gloss`, `trainer_afterpractice`, `bartender_afterglow`, `glasses_catalog_tease`, and `resort_heat_editorial` as reusable modules rather than one-off prompt dumps.
- Keep `x_main` and `x_alt` apart through `distance`, `texture`, `profession`, and `continuation pressure`, not by simply increasing exposure.
- Let `wardrobe_capsule`, `camera_bias`, and `voice_guide` from `character.yml` decide how the same family bends for each cluster.

## Do Not

- Hide multiple experiments inside one template.
- Use explicit or unsafe public-surface framing.
- Rewrite canon features that belong in `character.yml`.
- Do not allow `foot-only macro`, `toe close-up`, `crotch-led framing`, `school-coded styling`, `voyeur framing`, or `explicit wet tee` to enter public-surface families.

## Return

Return a prompt family file with:

- a clear use case
- a stable skeleton
- negative additions
- route hints
- metadata tags
