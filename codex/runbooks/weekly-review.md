# Weekly Review Runbook

Run this sequence once per week before making structural changes.

## Load

1. Read the file at `project.active_weekly_review_file`.
2. Read `experiments/active-hypotheses.yml`.
3. Read `settings/ops-config.yml`.
4. Read the prompt families that were active this week.
5. Read `ops/caption-playbook.md` and `routing/route-map.csv`.

## Review Results

1. Rank packages by surface and by route.
2. Separate wins caused by image strength from wins caused by route or caption strength.
3. Note whether the week improved discovery, paid conversion, or retention.

## Protect Invariants

1. Reject any proposed change that weakens adult coding, canon face, or public-safe boundaries.
2. Reject any change that relies on cross-account near-duplicates.
3. Reject any conclusion that is not tied to a package, template, or route.

## Decide Changes

1. Choose at most three follow-up actions.
2. Prefer changing only one of `template_family`, `caption_pattern`, `route_pattern`, or `posting_time_window`.
3. Update `experiments/active-hypotheses.yml` before updating prompt families.

## Write Back

1. Update the file at `project.active_weekly_review_file`.
2. Update the winning prompt family file if confidence is high enough.
3. Update `ops/caption-playbook.md` only when the result generalizes across multiple packages.
4. Update `routing/route-map.csv` only when route behavior changes.

## End State

Leave the week with:

- a clear winner list
- a clear kill list
- one focused next experiment per surface
