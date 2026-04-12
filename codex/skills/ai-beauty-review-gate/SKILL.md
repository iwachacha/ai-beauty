---
name: ai-beauty-review-gate
description: Score and classify generated assets for this repo using the defined rubric and surface rules. Use when Codex needs to review images, assign `public_safe` or `paid_only`, reject weak assets, or document duplicate and safety risks before packaging.
---

# AI Beauty Review Gate

Treat review as a structured gate, not a vibes-only pick list.

## Load

1. Read `ops/review-policy.md`.
2. Read `settings/ops-config.yml`.
3. Read the active character file at `characters/<active_character>/character.yml`.
4. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
5. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `16` to `22`.
6. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` when judging TenAigen-like visual quality.
7. Read the prompt family file used to generate the assets.

## Score

Score each asset from `0` to `5` on:

- realism
- character consistency
- attention pull
- scenario clarity
- public-safety fit
- paid potential
- duplicate risk
- Add a `boundary_note` whenever an asset is near the `x_main` / `x_alt` / `fanvue` edge.

## Classify

- Mark `public_safe` only if it cleanly fits the intended public surface.
- Mark `paid_only` when the asset is strong but better reserved for non-public continuation.
- Mark `reject` when anatomy, age coding, realism, or duplication risk breaks the threshold.
- Do not blanket-reject `foot_forward_pov`, `wet_skin_sheen`, `body_milk_gloss`, or `adult underlayer glimpse in private room`; classify them by the boundary map instead.
- Escalate to `paid_only` when a public-safe motif drifts into `point-read`, stronger underlayer visibility, or continuity-only heat.

## Return

Return a compact table or JSON-ready structure that includes:

- `asset_id`
- per-axis scores
- `surface_label`
- `reject_reason`
- `boundary_note`
- `route_fit_note`
