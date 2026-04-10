---
name: ai-beauty-analytics-loop
description: Turn posting results into controlled improvements for this repo. Use when Codex needs to review package performance, update weekly learnings, propose the next experiment, or decide whether to adjust prompt families, route patterns, or captions.
---

# AI Beauty Analytics Loop

Translate results into small, traceable changes.

## Load

1. Read `settings/ops-config.yml`.
2. Read `experiments/active-hypotheses.yml`.
3. Read the file at `project.active_weekly_review_file`.
4. Read `ops/caption-playbook.md`.
5. Read the prompt families and route rows touched by the winning or losing packages.

## Analyze

- Compare by package first, then by template family, route, and caption pattern.
- Separate image quality wins from routing or copy wins.
- Tie every recommendation to a concrete package or hypothesis.

## Change Discipline

- Recommend at most three actions per cycle.
- Prefer changing one variable at a time.
- Update `experiments/active-hypotheses.yml` before broad playbook changes.

## Return

Return:

- winners
- failures
- confidence level
- the next smallest useful change
