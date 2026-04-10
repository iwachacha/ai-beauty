---
name: ai-beauty-x-packager
description: Build queue-ready X packages for the main and alt accounts in this repo. Use when Codex needs to turn approved assets into captions, route assignments, schedule suggestions, and JSONL rows while keeping main and alt meaningfully different.
---

# AI Beauty X Packager

Package for discovery first, then route to the next step.

## Load

1. Read `ops/posting-rules.md`.
2. Read `ops/caption-playbook.md`.
3. Read `routing/route-map.csv`.
4. Read the relevant prompt family file.
5. Read `queues/x-posts.jsonl` if you need to avoid queue collisions.
6. Treat `queues/x-posts.jsonl` as staging and sync it into SQLite with `python scripts/queue_ops.py sync-jsonl-to-db --kind x`.

## Build

- Choose the correct account role: `x_main` for softer discovery, `x_alt` for sharper teaser tests.
- Assign one `route_id` to every package.
- Keep captions short and image-led.
- Ensure visible or copy-level delta between main and alt packages.

## Queue Schema

Write rows that include:

- `account_id`
- `package_id`
- `scheduled_at`
- `priority`
- `route_id`
- `surface`
- `status`
- `template_family`
- `caption_pattern`
- `asset_ids`

## Do Not

- Reuse the same image crop across accounts.
- Reuse the same caption with only tiny edits.
- Use aggressive spammy CTAs on `x_main`.
