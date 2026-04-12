---
name: ai-beauty-comfyui-runner
description: Plan and document controlled ComfyUI generation runs for this repo. Use when Codex needs to turn prompt families into repeatable batches, define workflow presets and metadata expectations, or keep generation experiments comparable across days.
---

# AI Beauty ComfyUI Runner

Use this skill to make generation repeatable even when the actual workflow JSON lives outside the repo.

## Load

1. Read `settings/ops-config.yml`.
2. Read `settings/account-roster.yml`.
3. Read the target prompt family file under `prompts/`.
4. Read the active character file at `characters/<active_character>/character.yml`.
5. Read `workflows/comfyui/run-cards/run-card-template.yml`.
6. Read any relevant example file under `workflows/comfyui/run-cards/examples/` before creating a new run card.
7. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
8. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `16` to `21`.
9. Read `experiments/active-hypotheses.yml` when the run is part of a live test.
10. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` when the run is benchmarked against TenAigen-like image quality.
11. Read `workflows/comfyui/presets/manifest.yml` and the target preset file under `workflows/comfyui/presets/`.

## Plan Runs

- Keep batch size and variation budget within `settings/ops-config.yml`.
- Freeze all non-tested variables before changing a test variable.
- Capture `character_id`, `cluster_id`, `template_id`, `workflow_id`, `seed`, `sampler`, `steps`, `cfg`, `model`, `lora_set`, `surface`, `route_id`, `tension_module`, `texture_anchor`, `profession_anchor`, `continuity_source`, and `ethnicity_profile`.
- Keep one run card per batch so winning images can be traced back.
- Keep the preset fixed while testing a prompt variable.
- Keep one character cluster per run card.
- Freeze ethnicity and canon face when comparing prompt families across clusters.
- Capture `story_beat`, `location_anchor`, `wardrobe_group`, and `camera_bias` whenever they materially affect continuity.

## Prefer

- One family per batch.
- One hypothesis per controlled run.
- Consistent lighting logic and lens logic inside a comparison set.
- One `tension_module` and one `texture_anchor` per comparison set.
- One lived-in story beat that the whole batch can share.

## Return

Return a run card with:

- batch goal
- character cluster
- fixed variables
- changed variables
- workflow preset name
- surface boundary note
- metadata fields that must be exported
