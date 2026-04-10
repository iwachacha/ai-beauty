---
name: ai-beauty-fanvue-packager
description: Build continuation-focused Fanvue packages for this repo. Use when Codex needs to turn strong teaser assets into paid package outlines, onboarding assets, welcome flows, or queue-ready package rows that feel like the next scene instead of a disconnected upsell.
---

# AI Beauty Fanvue Packager

Treat Fanvue as continuity, reward, and retention.

## Load

1. Read `prompts/fanvue/continuation-set.md`.
2. Read `ops/caption-playbook.md`.
3. Read `routing/route-map.csv`.
4. Read `queues/fanvue-packages.jsonl` when packaging against the live queue.
5. Treat `queues/fanvue-packages.jsonl` as staging and sync it into SQLite with `python scripts/queue_ops.py sync-jsonl-to-db --kind fanvue`.

## Build

- Start from a source teaser or teaser family.
- Keep the first paid asset adjacent to the teaser mood.
- Build the set as one scene arc.
- Map every package to a route and a package goal such as welcome or renewal.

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
- `source_teaser_package_id`
- `asset_ids`

## Do Not

- Break face canon between teaser and paid set.
- Promise a continuation the asset sequence does not actually deliver.
- Create a package with no retention or onboarding purpose.
