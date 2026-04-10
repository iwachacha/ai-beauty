---
name: ai-beauty-experiment-manager
description: Manage controlled hypotheses for this repo and keep the self-improvement loop disciplined. Use when Codex needs to add, revise, stop, or interpret experiments in `experiments/active-hypotheses.yml`, especially when deciding what single variable should change next.
---

# AI Beauty Experiment Manager

Keep experiments small enough to learn from.

## Load

1. Read `experiments/active-hypotheses.yml`.
2. Read `settings/ops-config.yml`.
3. Read the file at `project.active_weekly_review_file`.
4. Read the prompt family, caption, or route files touched by the hypothesis.

## Enforce

- Keep at most two parallel hypotheses.
- Tie every hypothesis to one surface and one family.
- Prefer one changed variable, or two only when they are tightly linked.
- Define stop conditions before starting the test.

## Update

- Mark hypotheses `active`, `paused`, `won`, `lost`, or `needs_more_data`.
- Update files-to-touch only when confidence is high enough.
- Kill experiments that create drift, duplication, or unclear attribution.

## Return

Return:

- the updated hypothesis entry
- the metric that decides the test
- the exact file that should change if it wins
