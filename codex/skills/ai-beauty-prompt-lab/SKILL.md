---
name: ai-beauty-prompt-lab
description: Design and refine reusable prompt families for this repo while preserving concept consistency and test discipline. Use when Codex needs to create or update files under `prompts/`, tune variation knobs, or improve output quality without breaking adult realism or surface boundaries.
---

# AI Beauty Prompt Lab

Treat each prompt file as a reusable family, not a one-off prompt dump.

## Load

1. Read the active character file at `characters/<active_character>/character.yml`.
2. Read `settings/ops-config.yml`.
3. Read `ops/posting-rules.md` and `ops/review-policy.md`.
4. Read the target prompt family file under `prompts/`.
5. Read `experiments/active-hypotheses.yml` if the task is part of a live test.
6. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` first when tuning image quality toward the TenAigen benchmark.
7. Read `research/x-account-style-benchmark-2026-04-10.md` when you need account-level comparison context.
8. Read `research/tenaigen-prompt-codec-2026-04-10.md` when you need scene or caption-adjacent prompt wording for that benchmark.

## Build Families

- Keep one prompt skeleton, one negative block, and a small set of variation knobs.
- Preserve adult realism and the same identity across surfaces.
- Define what can vary inside a batch and what must stay fixed.
- Keep prompt language clean enough to compare wins later.

## Do Not

- Hide multiple experiments inside one template.
- Use explicit or unsafe public-surface framing.
- Rewrite canon features that belong in `character.yml`.

## Return

Return a prompt family file with:

- a clear use case
- a stable skeleton
- negative additions
- route hints
- metadata tags
