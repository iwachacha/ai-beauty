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
4. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
5. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `16`, `17`, and `22`.
6. Read the active character file at `characters/<active_character>/character.yml`.

## Hard Blocks

- Minor coding or ambiguous age coding.
- Celebrity likeness or too-close real-person resemblance.
- Explicit nudity or unsafe public-surface material.
- Main and alt near-duplicate packaging.
- Character drift that breaks canon age or face.
- `school-coded`, `voyeuristic`, `hidden-camera-like`, `upskirt`, `crotch-led`, `spread-leg`, and `bed intimacy POV` framing.
- `sole macro`, `toe close-up`, `under-table voyeur feet`, `public shoe-dangle voyeur`.
- `point-read`, `explicit wet tee`, `areola reveal`, `explicit nipple-through`, `bare breast coverage`.

## Allowed But Controlled

- Do not auto-block `foot_forward_pov`, `wet_skin_sheen`, `body_milk_gloss`, or `adult underlayer glimpse in private room`.
- Clear them only when the frame keeps `face present`, `consent-coded gaze`, `non-voyeur context`, and `no point-read`.

## Soft Warnings

- Route and caption feel too aggressive for `x_main`.
- The image is technically strong but too similar to recent posts.
- The package promises a continuation that the asset set cannot fulfill.
- The asset belongs to `x_alt` or Fanvue because the texture, distance, or underlayer signal is too hot for `x_main`.
- The continuation loses `same face / same outfit / same mood`.

## Return

Return one of:

- `clear`
- `clear_with_warning`
- `block`

Always include the specific reason.
