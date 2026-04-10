# Daily Ops Runbook

Run this sequence when preparing a normal operating day for the active character.

## Load

1. Read `settings/ops-config.yml`.
2. Read `settings/codex-agent-config.yml`.
3. Read the active character file at `characters/<active_character>/character.yml`.
4. Read `ops/posting-rules.md`, `ops/review-policy.md`, and `ops/caption-playbook.md`.
5. Read `experiments/active-hypotheses.yml`.
6. Read `routing/route-map.csv`.
7. Read `research/tenaigen-visual-quality-codec-2026-04-10.md` before tuning image quality.
8. Read only the prompt family files needed for today.
9. Read the matching ComfyUI preset under `workflows/comfyui/presets/`.

## Decide Today's Shape

1. Pick one `x_main` family and one `x_alt` family.
2. Keep weekly experiments to at most two active hypotheses.
3. Do not change more than one meaningful variable inside a single test.

## Generate

1. Create one controlled batch per family.
2. Keep metadata complete for every asset.
3. Pick the preset that matches the target surface before changing prompt variables.
4. Stop immediately if age coding, face drift, or public-surface boundary drift appears.

## Review

1. Score realism, character consistency, attention pull, scenario clarity, public-safety fit, paid potential, and duplicate risk.
2. Classify each asset as `public_safe`, `paid_only`, or `reject`.
3. Write down reject reasons instead of silently deleting learning value.

## Package

1. Build `x_main` and `x_alt` packages with clearly different frames or copy.
2. Map every package to a `route_id`.
3. Write approved `x` packages to the staging file in `queues/x-posts.jsonl`.
4. Build at least one continuation candidate for `queues/fanvue-packages.jsonl` when teaser quality is high enough.
5. Sync staging rows into the SQLite live queue with `python scripts/queue_ops.py sync-jsonl-to-db --kind both`.

## Capture

1. Check metrics at roughly 10 minutes, 1 hour, and 24 hours.
2. Record only the smallest set of signals needed to compare packages.
3. Update the file at `project.active_weekly_review_file` with early wins or failures.

## Stop Conditions

- Stop if public-safe boundaries blur.
- Stop if the main and alt queues become visually too similar.
- Stop if you cannot explain what variable is under test.
