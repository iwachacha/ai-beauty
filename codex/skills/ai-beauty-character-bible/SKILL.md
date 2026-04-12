---
name: ai-beauty-character-bible
description: Maintain and carefully update the active character canon used by this repo. Use when Codex needs to create or revise `characters/*/character.yml`, tighten face or tone consistency, or prevent concept drift while still incorporating measured learnings.
---

# AI Beauty Character Bible

Treat the active character file at `characters/<active_character>/character.yml` as the canon source.

## Load

1. Read `characters/README.md`.
2. Read the active character file at `characters/<active_character>/character.yml`.
3. Read `settings/ops-config.yml`.
4. Read `ops/posting-rules.md`.
5. Read `research/ai-beauty-integration-crosswalk-2026-04-12.md`.
6. Read `research/ai-beauty-deep-research-2026-04-12.md`, prioritizing sections `15` to `19`.
7. Read the file at `project.active_weekly_review_file` only if the requested change comes from measured results.

## Protect

- Keep the character unmistakably adult.
- Keep the face stable before changing wardrobe or scenario breadth.
- Keep `lifestyle_system`, `wardrobe_capsule`, `camera_bias`, and `voice_guide` aligned so the same person still feels lived-in across batches.
- Preserve the same public, alt, and paid tone relationship.
- Reject updates that make the character younger, more doll-like, or celebrity-adjacent.
- Keep scenario expansion focused on `after-hours`, `private-room`, `body texture`, and `profession breadth` without turning the character into a different person.

## Update Carefully

- Edit face, body, tone, and worldbuilding only when the change solves a clear problem.
- Prefer tightening canon tokens over rewriting the whole character.
- Use measured learning to refine the character; do not let one post dictate identity.
- Add new world anchors and texture cues more readily than you add new face or age descriptors.
- When scaling to more clusters, differentiate with city, profession, prop logic, wardrobe, and caption temperature before changing ethnicity or exposure.

## Return

Return:

- the updated `character.yml`
- a short drift-risk note
- any prompt families that must be refreshed because of the change
