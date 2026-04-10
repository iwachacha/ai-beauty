---
name: ai-beauty-comfyui-runner
description: Plan and document controlled ComfyUI generation runs for this repo. Use when Codex needs to turn prompt families into repeatable batches, define workflow presets and metadata expectations, or keep generation experiments comparable across days.
---

# AI Beauty ComfyUI Runner

Use this skill to make generation repeatable even when the actual workflow JSON lives outside the repo.

## Load

1. Read `settings/ops-config.yml`.
2. Read the target prompt family file under `prompts/`.
3. Read the active character file at `characters/<active_character>/character.yml`.
4. Read `experiments/active-hypotheses.yml` when the run is part of a live test.
5. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` when the run is benchmarked against TenAigen-like image quality.
6. Read `workflows/comfyui/presets/manifest.yml` and the target preset file under `workflows/comfyui/presets/`.

## Plan Runs

- Keep batch size and variation budget within `settings/ops-config.yml`.
- Freeze all non-tested variables before changing a test variable.
- Capture `character_id`, `template_id`, `workflow_id`, `seed`, `sampler`, `steps`, `cfg`, `model`, and `lora_set`.
- Keep one run card per batch so winning images can be traced back.
- Keep the preset fixed while testing a prompt variable.

## Prefer

- One family per batch.
- One hypothesis per controlled run.
- Consistent lighting logic and lens logic inside a comparison set.

## Return

Return a run card with:

- batch goal
- fixed variables
- changed variables
- workflow preset name
- metadata fields that must be exported
