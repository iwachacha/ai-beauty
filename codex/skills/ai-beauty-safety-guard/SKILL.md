---
name: ai-beauty-safety-guard
description: Enforce the non-negotiable safety, platform, and anti-drift constraints for this repo. Use before generation, review, packaging, or publishing when Codex must check adult-only framing, public-surface fit, real-person similarity, duplicate risk, or any boundary that should block the workflow.
---

# AI Beauty Safety Guard

Block risky work early.

## Load

1. Read `settings/ops-config.yml`.
2. Read `ops/posting-rules.md`.
3. Read `ops/review-policy.md`.
4. Read the active character file at `characters/<active_character>/character.yml`.

## Hard Blocks

- Minor coding or ambiguous age coding.
- Celebrity likeness or too-close real-person resemblance.
- Explicit nudity or unsafe public-surface material.
- Main and alt near-duplicate packaging.
- Character drift that breaks canon age or face.

## Soft Warnings

- Route and caption feel too aggressive for `x_main`.
- The image is technically strong but too similar to recent posts.
- The package promises a continuation that the asset set cannot fulfill.

## Return

Return one of:

- `clear`
- `clear_with_warning`
- `block`

Always include the specific reason.
