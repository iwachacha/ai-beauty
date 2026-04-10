---
name: ai-beauty-character-bible
description: Maintain and carefully update the active character canon used by this repo. Use when Codex needs to create or revise `characters/*/character.yml`, tighten face or tone consistency, or prevent concept drift while still incorporating measured learnings.
---

# AI Beauty Character Bible

Treat the active character file at `characters/<active_character>/character.yml` as the canon source.

## Load

1. Read the active character file at `characters/<active_character>/character.yml`.
2. Read `settings/ops-config.yml`.
3. Read `ops/posting-rules.md`.
4. Read the file at `project.active_weekly_review_file` only if the requested change comes from measured results.

## Protect

- Keep the character unmistakably adult.
- Keep the face stable before changing wardrobe or scenario breadth.
- Preserve the same public, alt, and paid tone relationship.
- Reject updates that make the character younger, more doll-like, or celebrity-adjacent.

## Update Carefully

- Edit face, body, tone, and worldbuilding only when the change solves a clear problem.
- Prefer tightening canon tokens over rewriting the whole character.
- Use measured learning to refine the character; do not let one post dictate identity.

## Return

Return:

- the updated `character.yml`
- a short drift-risk note
- any prompt families that must be refreshed because of the change
