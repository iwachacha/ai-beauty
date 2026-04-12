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
        "settings/account-roster.yml",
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
        "active_cluster",
        "account_roster_file",
        "active_week_label",
        "active_weekly_review_file",
    ]
    for key in required_keys:
        if key not in project_cfg:
            errors.append(f"Missing project setting: {key}")

    active_character = str(project_cfg.get("active_character", ""))
    active_cluster = str(project_cfg.get("active_cluster", ""))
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

    if active_cluster and not str(active_cluster).strip():
        errors.append("project.active_cluster must not be empty")

    for character_id in project_cfg.get("bench_characters", []):
        rel = ROOT / "characters" / str(character_id) / "character.yml"
        if not rel.exists():
            errors.append(f"Bench character file missing: characters/{character_id}/character.yml")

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


def validate_character_files(errors: list[str]) -> dict[str, dict[str, object]]:
    character_index: dict[str, dict[str, object]] = {}
    required_top_level = [
        "id",
        "display_name",
        "account_cluster_hint",
        "adult_explicitly_confirmed",
        "ethnicity_profile",
        "home_base",
        "core_concept",
        "appearance",
        "canon_tokens",
        "worldbuilding",
        "lifestyle_system",
        "wardrobe_capsule",
        "camera_bias",
        "voice_guide",
        "continuity_contract",
        "content_pillars",
        "surface_boundaries",
        "lane_notes",
        "drift_watchlist",
        "starter_templates",
    ]

    for path in sorted((ROOT / "characters").glob("*/character.yml")):
        rel = path.relative_to(ROOT)
        try:
            payload = load_yaml(path)
        except Exception as exc:
            errors.append(f"Character parse failed: {rel}: {exc}")
            continue

        if not isinstance(payload, dict):
            errors.append(f"Character file must contain a mapping: {rel}")
            continue

        character_id = str(payload.get("id", ""))
        if not character_id:
            errors.append(f"Character missing id: {rel}")
            continue
        if path.parent.name != character_id:
            errors.append(
                f"Character id must match directory name: {rel} has `{character_id}`"
            )
        if character_id in character_index:
            errors.append(f"Duplicate character id: {character_id}")
            continue

        for key in required_top_level:
            if key not in payload:
                errors.append(f"Character missing key `{key}`: {rel}")

        if payload.get("adult_explicitly_confirmed") is not True:
            errors.append(f"Character must explicitly confirm adulthood: {rel}")

        for field in ("account_cluster_hint", "ethnicity_profile", "home_base"):
            if not str(payload.get(field, "")).strip():
                errors.append(f"Character field `{field}` must not be empty: {rel}")

        worldbuilding = payload.get("worldbuilding", {})
        if len(worldbuilding.get("signature_props", [])) < 3:
            errors.append(f"Character needs at least 3 signature_props: {rel}")
        if len(worldbuilding.get("weekly_story_beats", [])) < 3:
            errors.append(f"Character needs at least 3 weekly_story_beats: {rel}")

        lifestyle_system = payload.get("lifestyle_system", {})
        if len(lifestyle_system.get("signature_places", [])) < 3:
            errors.append(f"Character needs at least 3 lifestyle signature_places: {rel}")

        wardrobe_capsule = payload.get("wardrobe_capsule", {})
        for key in ("work", "off_duty", "alt_lane"):
            if len(wardrobe_capsule.get(key, [])) < 2:
                errors.append(f"Character wardrobe `{key}` needs at least 2 items: {rel}")

        camera_bias = payload.get("camera_bias", {})
        if len(camera_bias.get("preferred_frames", [])) < 2:
            errors.append(f"Character needs at least 2 camera preferred_frames: {rel}")

        voice_guide = payload.get("voice_guide", {})
        if len(voice_guide.get("favored_phrases", [])) < 2:
            errors.append(f"Character needs at least 2 favored_phrases: {rel}")

        continuity_contract = payload.get("continuity_contract", {})
        for key in ("main_to_alt_hold", "fanvue_opening_requirements", "do_not_break"):
            if len(continuity_contract.get(key, [])) < 2:
                errors.append(f"Character continuity `{key}` needs at least 2 items: {rel}")

        content_pillars = payload.get("content_pillars", {})
        for key in ("x_main", "x_alt", "fanvue"):
            if not content_pillars.get(key):
                errors.append(f"Character content_pillars missing `{key}`: {rel}")

        surface_boundaries = payload.get("surface_boundaries", {})
        for key in ("public_safe", "paid_only"):
            if key not in surface_boundaries:
                errors.append(f"Character surface_boundaries missing `{key}`: {rel}")

        for dir_name in ("face_refs", "outfit_refs", "location_refs"):
            if not (path.parent / dir_name).exists():
                errors.append(f"Character directory missing `{dir_name}`: {path.parent.relative_to(ROOT)}")

        character_index[character_id] = payload

    return character_index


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


def load_workflow_ids(errors: list[str]) -> set[str]:
    workflow_ids: set[str] = set()
    manifest = load_yaml(ROOT / "workflows" / "comfyui" / "presets" / "manifest.yml")
    for entry in manifest.get("presets", []):
        workflow_id = entry.get("workflow_id")
        if workflow_id:
            workflow_ids.add(str(workflow_id))
    if not workflow_ids:
        errors.append("No workflow_ids found in workflows/comfyui/presets/manifest.yml")
    return workflow_ids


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


def validate_account_roster(
    project_cfg: dict[str, object],
    character_index: dict[str, dict[str, object]],
    route_ids: set[str],
    errors: list[str],
) -> None:
    roster_rel = str(project_cfg.get("account_roster_file", ""))
    if not roster_rel:
        return

    path = ROOT / roster_rel
    if not path.exists():
        errors.append(f"Missing account roster file: {roster_rel}")
        return

    roster = load_yaml(path)
    portfolio = roster.get("portfolio", {})
    clusters = portfolio.get("clusters", [])
    active_cluster = str(portfolio.get("active_cluster", ""))
    project_active_cluster = str(project_cfg.get("active_cluster", ""))
    active_character = str(project_cfg.get("active_character", ""))
    cluster_ids: set[str] = set()

    for cluster in clusters:
        cluster_id = str(cluster.get("cluster_id", ""))
        if not cluster_id:
            errors.append("Account roster cluster missing cluster_id")
            continue
        if cluster_id in cluster_ids:
            errors.append(f"Duplicate cluster_id in account roster: {cluster_id}")
        cluster_ids.add(cluster_id)

        character_id = str(cluster.get("character_id", ""))
        if not character_id:
            errors.append(f"Account roster cluster missing character_id: {cluster_id}")
        elif not (ROOT / "characters" / character_id / "character.yml").exists():
            errors.append(
                f"Account roster references missing character file: characters/{character_id}/character.yml"
            )
        elif str(character_index.get(character_id, {}).get("account_cluster_hint", "")) != cluster_id:
            errors.append(
                f"Account roster cluster_id must match character account_cluster_hint: {cluster_id}"
            )

        if len(cluster.get("generation_bias", [])) < 2:
            errors.append(f"Account roster cluster needs generation_bias entries: {cluster_id}")
        if len(cluster.get("differentiation_guardrails", [])) < 2:
            errors.append(f"Account roster cluster needs differentiation_guardrails: {cluster_id}")

        launch_readiness = cluster.get("launch_readiness", {})
        for key in (
            "canon_ready",
            "prompt_ready",
            "continuity_assets_ready",
            "run_card_examples_ready",
        ):
            if key not in launch_readiness:
                errors.append(f"Account roster cluster missing launch_readiness `{key}`: {cluster_id}")

        surfaces = cluster.get("surfaces", {})
        for key in ("x_main", "x_alt", "fanvue"):
            if not surfaces.get(key):
                errors.append(f"Account roster cluster missing surface `{key}`: {cluster_id}")

        route_profile = cluster.get("route_profile", {})
        for surface, routes in route_profile.items():
            for route_id in routes or []:
                if route_id not in route_ids:
                    errors.append(
                        f"Account roster cluster references unknown route_id `{route_id}` on {surface}: {cluster_id}"
                    )

    if active_cluster and active_cluster not in cluster_ids:
        errors.append(f"Account roster active_cluster missing from clusters: {active_cluster}")

    if project_active_cluster and project_active_cluster != active_cluster:
        errors.append("project.active_cluster must match settings/account-roster.yml active_cluster")

    if project_active_cluster:
        for cluster in clusters:
            if str(cluster.get("cluster_id", "")) == project_active_cluster:
                if str(cluster.get("character_id", "")) != active_character:
                    errors.append(
                        "project.active_cluster must point to the same character as project.active_character"
                    )
                break


def validate_run_card_examples(
    character_index: dict[str, dict[str, object]],
    workflow_ids: set[str],
    route_ids: set[str],
    errors: list[str],
) -> None:
    examples_dir = ROOT / "workflows" / "comfyui" / "run-cards" / "examples"
    if not examples_dir.exists():
        errors.append("Missing run-card examples directory: workflows/comfyui/run-cards/examples")
        return

    example_paths = sorted(examples_dir.glob("*.yml"))
    if not example_paths:
        errors.append("Run-card examples directory must include at least one example file")
        return

    for path in example_paths:
        rel = path.relative_to(ROOT)
        try:
            payload = load_yaml(path)
        except Exception as exc:
            errors.append(f"Run-card example parse failed: {rel}: {exc}")
            continue

        run_card = payload.get("run_card", {})
        if not isinstance(run_card, dict):
            errors.append(f"Run-card example missing `run_card` mapping: {rel}")
            continue

        for key in (
            "character_id",
            "cluster_id",
            "workflow_id",
            "surface",
            "route_id",
            "fixed_variables",
            "active_modules",
            "review_expectation",
            "quality_checks",
        ):
            if key not in run_card:
                errors.append(f"Run-card example missing `{key}`: {rel}")

        character_id = str(run_card.get("character_id", ""))
        cluster_id = str(run_card.get("cluster_id", ""))
        workflow_id = str(run_card.get("workflow_id", ""))
        route_id = str(run_card.get("route_id", ""))
        surface = str(run_card.get("surface", ""))

        if character_id not in character_index:
            errors.append(f"Run-card example references unknown character_id `{character_id}`: {rel}")
        elif str(character_index[character_id].get("account_cluster_hint", "")) != cluster_id:
            errors.append(f"Run-card example cluster mismatch for `{character_id}`: {rel}")

        if workflow_id and workflow_id not in workflow_ids:
            errors.append(f"Run-card example references unknown workflow_id `{workflow_id}`: {rel}")
        if route_id and route_id not in route_ids:
            errors.append(f"Run-card example references unknown route_id `{route_id}`: {rel}")
        if surface not in {"public_safe", "paid_only"}:
            errors.append(f"Run-card example surface must be public_safe or paid_only: {rel}")

        fixed_variables = run_card.get("fixed_variables", {})
        for key in ("location_anchor", "wardrobe_group", "story_beat"):
            if not str(fixed_variables.get(key, "")).strip():
                errors.append(f"Run-card example fixed_variables missing `{key}`: {rel}")

        active_modules = run_card.get("active_modules", {})
        for key in ("tension_module", "texture_anchor", "profession_anchor", "camera_bias"):
            if not str(active_modules.get(key, "")).strip():
                errors.append(f"Run-card example active_modules missing `{key}`: {rel}")

        review_expectation = run_card.get("review_expectation", {})
        if review_expectation.get("target_surface") != surface:
            errors.append(f"Run-card example target_surface must match surface: {rel}")
        if len(run_card.get("quality_checks", [])) < 2:
            errors.append(f"Run-card example needs at least 2 quality_checks: {rel}")


def main() -> int:
    errors: list[str] = []
    validate_yaml_files(errors)
    validate_python_scripts(errors)
    validate_skill_frontmatter(errors)
    project_cfg = validate_project_settings(errors)
    character_index = validate_character_files(errors)
    validate_workflow_presets(errors)
    workflow_ids = load_workflow_ids(errors)
    route_ids = load_routes(errors)
    validate_jsonl(route_ids, errors)
    validate_file_references(project_cfg, errors)
    validate_account_roster(project_cfg, character_index, route_ids, errors)
    validate_run_card_examples(character_index, workflow_ids, route_ids, errors)

    if errors:
        print("VALIDATION_FAILED")
        for error in errors:
            print(error)
        return 1

    print("VALIDATION_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
