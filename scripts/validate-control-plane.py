from __future__ import annotations

import csv
import json
import py_compile
import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def load_yaml(path: Path) -> object:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def resolve_special_path(rel: str, project_cfg: dict[str, object]) -> str:
    active_character = str(project_cfg["active_character"])
    active_weekly_review_file = str(project_cfg["active_weekly_review_file"])
    return (
        rel.replace("<active>", active_character)
        .replace("<active_character>", active_character)
        .replace("<active_weekly_review_file>", active_weekly_review_file)
    )


def validate_yaml_files(errors: list[str]) -> None:
    for rel in [
        "settings/ops-config.yml",
        "settings/codex-agent-config.yml",
        "experiments/active-hypotheses.yml",
        "workflows/comfyui/presets/manifest.yml",
    ]:
        path = ROOT / rel
        try:
            load_yaml(path)
        except Exception as exc:
            errors.append(f"YAML parse failed: {rel}: {exc}")


def validate_python_scripts(errors: list[str]) -> None:
    for rel in [
        "scripts/validate-control-plane.py",
        "scripts/queue_ops.py",
    ]:
        path = ROOT / rel
        try:
            py_compile.compile(str(path), doraise=True)
        except Exception as exc:
            errors.append(f"Python compile failed: {rel}: {exc}")


def validate_skill_frontmatter(errors: list[str]) -> None:
    for path in (ROOT / "codex" / "skills").rglob("SKILL.md"):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        rel = path.relative_to(ROOT)
        if not match:
            errors.append(f"Missing frontmatter: {rel}")
            continue
        try:
            data = yaml.safe_load(match.group(1))
        except Exception as exc:
            errors.append(f"Frontmatter parse failed: {rel}: {exc}")
            continue
        if sorted(data.keys()) != ["description", "name"]:
            errors.append(f"Unexpected frontmatter keys: {rel}: {sorted(data.keys())}")


def validate_project_settings(errors: list[str]) -> dict[str, object]:
    ops_cfg = load_yaml(ROOT / "settings" / "ops-config.yml")
    project_cfg = ops_cfg.get("project", {})

    required_keys = [
        "active_character",
        "active_week_label",
        "active_weekly_review_file",
    ]
    for key in required_keys:
        if key not in project_cfg:
            errors.append(f"Missing project setting: {key}")

    active_character = str(project_cfg.get("active_character", ""))
    active_week_label = str(project_cfg.get("active_week_label", ""))
    active_weekly_review_file = str(project_cfg.get("active_weekly_review_file", ""))

    if active_character and not (ROOT / "characters" / active_character / "character.yml").exists():
        errors.append(
            f"Active character file missing: characters/{active_character}/character.yml"
        )

    if active_weekly_review_file and not (ROOT / active_weekly_review_file).exists():
        errors.append(f"Active weekly review file missing: {active_weekly_review_file}")

    if active_week_label and active_weekly_review_file and active_week_label not in active_weekly_review_file:
        errors.append(
            "project.active_week_label must appear inside project.active_weekly_review_file"
        )

    queue_cfg = ops_cfg.get("queue", {})
    live_db = queue_cfg.get("live_db")
    if not live_db:
        errors.append("Missing queue setting: live_db")
    staging_files = queue_cfg.get("staging_files", {})
    for key in ("x", "fanvue"):
        rel = staging_files.get(key)
        if not rel:
            errors.append(f"Missing queue staging file setting: {key}")
        elif not (ROOT / rel).exists():
            errors.append(f"Queue staging file missing: {rel}")

    return project_cfg


def validate_workflow_presets(errors: list[str]) -> None:
    manifest = load_yaml(ROOT / "workflows" / "comfyui" / "presets" / "manifest.yml")
    presets = manifest.get("presets", [])
    for entry in presets:
        rel = entry.get("path")
        if not rel:
            errors.append("Preset manifest entry missing path")
            continue
        path = ROOT / rel
        if not path.exists():
            errors.append(f"Preset file missing: {rel}")
            continue
        try:
            payload = load_yaml(path)
        except Exception as exc:
            errors.append(f"Preset parse failed: {rel}: {exc}")
            continue
        workflow = payload.get("workflow", {})
        if workflow.get("workflow_id") != entry.get("workflow_id"):
            errors.append(f"Preset workflow_id mismatch: {rel}")


def load_routes(errors: list[str]) -> set[str]:
    route_ids: set[str] = set()
    path = ROOT / "routing" / "route-map.csv"
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                route_id = row.get("route_id")
                if route_id:
                    route_ids.add(route_id)
    except Exception as exc:
        errors.append(f"CSV parse failed: routing/route-map.csv: {exc}")
    return route_ids


def validate_jsonl(route_ids: set[str], errors: list[str]) -> None:
    for rel in ["queues/x-posts.jsonl", "queues/fanvue-packages.jsonl"]:
        path = ROOT / rel
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except Exception as exc:
            errors.append(f"Read failed: {rel}: {exc}")
            continue
        for line_no, line in enumerate(lines, start=1):
            if not line.strip():
                continue
            try:
                payload = json.loads(line)
            except Exception as exc:
                errors.append(f"JSONL parse failed: {rel}:{line_no}: {exc}")
                continue
            route_id = payload.get("route_id")
            if route_id not in route_ids:
                errors.append(f"Unknown route_id in {rel}:{line_no}: {route_id}")


def validate_file_references(project_cfg: dict[str, object], errors: list[str]) -> None:
    agent_cfg = load_yaml(ROOT / "settings" / "codex-agent-config.yml")
    skill_dirs = sorted(path.name for path in (ROOT / "codex" / "skills").iterdir() if path.is_dir())
    agent_section = agent_cfg.get("agent", {})
    for rel in agent_section.get("required_companion_docs", []):
        if not (ROOT / rel).exists():
            errors.append(f"Missing required companion doc: {rel}")

    configured_skill_order = agent_section.get("primary_skill_order", [])
    missing_skills = [name for name in skill_dirs if name not in configured_skill_order]
    if missing_skills:
        errors.append(
            f"primary_skill_order missing installed skills: {', '.join(missing_skills)}"
        )
    extra_skills = [name for name in configured_skill_order if name not in skill_dirs]
    if extra_skills:
        errors.append(
            f"primary_skill_order references missing skills: {', '.join(extra_skills)}"
        )

    for stage, files in agent_cfg.get("read_order", {}).items():
        for rel in files:
            rel = resolve_special_path(rel, project_cfg)
            if not (ROOT / rel).exists():
                errors.append(f"Missing read_order file for {stage}: {rel}")

    experiments = load_yaml(ROOT / "experiments" / "active-hypotheses.yml")
    cycle = experiments.get("cycle", {})
    if cycle.get("active_character") != project_cfg.get("active_character"):
        errors.append("experiments.cycle.active_character must match project.active_character")
    if cycle.get("week_label") != project_cfg.get("active_week_label"):
        errors.append("experiments.cycle.week_label must match project.active_week_label")

    for hypothesis in experiments.get("hypotheses", []):
        for rel in hypothesis.get("files_to_update_if_win", []):
            if not (ROOT / rel).exists():
                errors.append(f"Missing hypothesis target for {hypothesis.get('id')}: {rel}")


def main() -> int:
    errors: list[str] = []
    validate_yaml_files(errors)
    validate_python_scripts(errors)
    validate_skill_frontmatter(errors)
    project_cfg = validate_project_settings(errors)
    validate_workflow_presets(errors)
    route_ids = load_routes(errors)
    validate_jsonl(route_ids, errors)
    validate_file_references(project_cfg, errors)

    if errors:
        print("VALIDATION_FAILED")
        for error in errors:
            print(error)
        return 1

    print("VALIDATION_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
