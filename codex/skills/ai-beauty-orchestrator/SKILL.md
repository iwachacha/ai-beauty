---
name: ai-beauty-orchestrator
description: Coordinate the end-to-end AI beauty operating loop in this repo across character, prompt, review, packaging, publishing, and analysis. Use when Codex needs to decide which repo-local skill to apply next, turn user goals into concrete ops actions, or run the daily and weekly workflow without drifting the concept.
---

# AI Beauty Orchestrator

Load `settings/codex-agent-config.yml` first, then `settings/ops-config.yml`, then the active character file.

## Read Order

1. Read `settings/codex-agent-config.yml`.
2. Read `settings/ops-config.yml`.
3. Read `settings/account-roster.yml`.
4. Read the active character file at `characters/<active_character>/character.yml`.
5. Read `ops/posting-rules.md`, `ops/review-policy.md`, and `ops/caption-playbook.md`.
6. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
7. Read `research/reference-images/tenaigen-last30-2026-04-12/README.md`.
8. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `12` to `22`.
9. Read `experiments/active-hypotheses.yml`.
10. Read `routing/route-map.csv`.
11. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` before image-quality tuning or review.
12. Read only the prompt families needed for the current task.

## Route Work

- Start by mapping the task into `design_philosophy`, `surface_boundary`, `skill_updates`, `prompt_family_updates`, `review_and_safety_updates`, and `experiment_backlog` when doing research integration work.
- Use `ai-beauty-safety-guard` before any generation, packaging, or publishing recommendation.
- Use `ai-beauty-character-bible` for canon changes.
- Use `ai-beauty-prompt-lab` for prompt family work.
- Use `ai-beauty-comfyui-runner` for batch planning and metadata discipline.
- Use `ai-beauty-review-gate` for classification and scoring.
- Use `ai-beauty-x-packager` and `ai-beauty-fanvue-packager` for queue-ready outputs.
- Use `ai-beauty-analytics-loop` and `ai-beauty-experiment-manager` for learning loops.

## Enforce

- Keep one active character as the center of the system.
- Treat each active account cluster as `one character across x_main / x_alt / fanvue`.
- Change only one major lever per experiment unless the user explicitly overrides that rule.
- Protect adult coding, canon face, and public-safe boundaries.
- Do not let `x_main` and `x_alt` collapse into near-duplicates.
- Keep `x_main` and `x_alt` separated by `distance`, `texture`, `profession`, and `continuation pressure`, not just by exposure.
- Keep Fanvue continuation coherent with `same face / same outfit / same mood`.

## Return

Return a concise ops artifact, not just advice. Prefer one of:

- a source-to-target crosswalk
- a prompt family update
- a reviewed asset decision table
- queue rows for `queues/x-posts.jsonl`
- a Fanvue package outline
- a weekly experiment decision
