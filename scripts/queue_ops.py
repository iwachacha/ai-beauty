from __future__ import annotations

import argparse
import csv
import json
import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "queues" / "live-queue.sqlite3"
QUEUE_FILES = {
    "x": ROOT / "queues" / "x-posts.jsonl",
    "fanvue": ROOT / "queues" / "fanvue-packages.jsonl",
}
TABLES = {
    "x": "x_posts",
    "fanvue": "fanvue_packages",
}
ALLOWED_STATUSES = {
    "draft",
    "queued",
    "ready",
    "posting",
    "posted",
    "paused",
    "rejected",
    "error",
}


@dataclass(frozen=True)
class QueueSchema:
    table: str
    required: tuple[str, ...]


SCHEMAS = {
    "x": QueueSchema(
        table="x_posts",
        required=(
            "account_id",
            "package_id",
            "scheduled_at",
            "priority",
            "route_id",
            "surface",
            "status",
            "template_family",
            "asset_ids",
        ),
    ),
    "fanvue": QueueSchema(
        table="fanvue_packages",
        required=(
            "account_id",
            "package_id",
            "scheduled_at",
            "priority",
            "route_id",
            "surface",
            "status",
            "template_family",
            "asset_ids",
        ),
    ),
}


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def connect(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS x_posts (
            package_id TEXT PRIMARY KEY,
            account_id TEXT NOT NULL,
            scheduled_at TEXT NOT NULL,
            priority INTEGER NOT NULL,
            route_id TEXT NOT NULL,
            surface TEXT NOT NULL,
            status TEXT NOT NULL,
            template_family TEXT NOT NULL,
            caption_pattern TEXT,
            source_teaser_package_id TEXT,
            payload_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS fanvue_packages (
            package_id TEXT PRIMARY KEY,
            account_id TEXT NOT NULL,
            scheduled_at TEXT NOT NULL,
            priority INTEGER NOT NULL,
            route_id TEXT NOT NULL,
            surface TEXT NOT NULL,
            status TEXT NOT NULL,
            template_family TEXT NOT NULL,
            caption_pattern TEXT,
            source_teaser_package_id TEXT,
            payload_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS queue_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            queue_kind TEXT NOT NULL,
            package_id TEXT NOT NULL,
            action TEXT NOT NULL,
            event_at TEXT NOT NULL,
            details_json TEXT NOT NULL
        );
        """
    )
    conn.commit()


def load_route_ids() -> set[str]:
    path = ROOT / "routing" / "route-map.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        return {row["route_id"] for row in csv.DictReader(handle) if row.get("route_id")}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            records.append(json.loads(line))
    return records


def sort_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        records,
        key=lambda item: (
            item.get("scheduled_at", ""),
            -int(item.get("priority", 0)),
            item.get("package_id", ""),
        ),
    )


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    lines = [json.dumps(record, ensure_ascii=False, separators=(",", ":")) for record in sort_records(records)]
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def validate_payload(kind: str, payload: dict[str, Any], route_ids: set[str]) -> None:
    schema = SCHEMAS[kind]
    missing = [field for field in schema.required if field not in payload]
    if missing:
        raise ValueError(f"{kind}:{payload.get('package_id', '<missing>')} missing fields: {', '.join(missing)}")
    if payload["route_id"] not in route_ids:
        raise ValueError(f"{kind}:{payload['package_id']} unknown route_id: {payload['route_id']}")
    if payload["status"] not in ALLOWED_STATUSES:
        raise ValueError(f"{kind}:{payload['package_id']} invalid status: {payload['status']}")
    if not isinstance(payload["asset_ids"], list) or not payload["asset_ids"]:
        raise ValueError(f"{kind}:{payload['package_id']} asset_ids must be a non-empty list")


def upsert_payload(conn: sqlite3.Connection, kind: str, payload: dict[str, Any]) -> None:
    now = utc_now()
    table = TABLES[kind]
    caption_pattern = payload.get("caption_pattern")
    source_teaser_package_id = payload.get("source_teaser_package_id")
    existing = conn.execute(f"SELECT created_at FROM {table} WHERE package_id = ?", (payload["package_id"],)).fetchone()
    created_at = existing["created_at"] if existing else now
    conn.execute(
        f"""
        INSERT INTO {table} (
            package_id, account_id, scheduled_at, priority, route_id, surface, status,
            template_family, caption_pattern, source_teaser_package_id, payload_json, created_at, updated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(package_id) DO UPDATE SET
            account_id=excluded.account_id,
            scheduled_at=excluded.scheduled_at,
            priority=excluded.priority,
            route_id=excluded.route_id,
            surface=excluded.surface,
            status=excluded.status,
            template_family=excluded.template_family,
            caption_pattern=excluded.caption_pattern,
            source_teaser_package_id=excluded.source_teaser_package_id,
            payload_json=excluded.payload_json,
            updated_at=excluded.updated_at
        """,
        (
            payload["package_id"],
            payload["account_id"],
            payload["scheduled_at"],
            int(payload["priority"]),
            payload["route_id"],
            payload["surface"],
            payload["status"],
            payload["template_family"],
            caption_pattern,
            source_teaser_package_id,
            json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
            created_at,
            now,
        ),
    )


def log_event(conn: sqlite3.Connection, kind: str, package_id: str, action: str, details: dict[str, Any]) -> None:
    conn.execute(
        """
        INSERT INTO queue_events (queue_kind, package_id, action, event_at, details_json)
        VALUES (?, ?, ?, ?, ?)
        """,
        (kind, package_id, action, utc_now(), json.dumps(details, ensure_ascii=False, separators=(",", ":"))),
    )


def sync_jsonl_to_db(conn: sqlite3.Connection, kind: str) -> int:
    route_ids = load_route_ids()
    records = read_jsonl(QUEUE_FILES[kind])
    for payload in records:
        validate_payload(kind, payload, route_ids)
        upsert_payload(conn, kind, payload)
        log_event(conn, kind, payload["package_id"], "sync_jsonl_to_db", {"source": str(QUEUE_FILES[kind])})
    conn.commit()
    return len(records)


def row_to_payload(row: sqlite3.Row) -> dict[str, Any]:
    payload = json.loads(row["payload_json"])
    payload.update(
        {
            "package_id": row["package_id"],
            "account_id": row["account_id"],
            "scheduled_at": row["scheduled_at"],
            "priority": row["priority"],
            "route_id": row["route_id"],
            "surface": row["surface"],
            "status": row["status"],
            "template_family": row["template_family"],
        }
    )
    if row["caption_pattern"] is not None:
        payload["caption_pattern"] = row["caption_pattern"]
    if row["source_teaser_package_id"] is not None:
        payload["source_teaser_package_id"] = row["source_teaser_package_id"]
    return payload


def export_db_to_jsonl(conn: sqlite3.Connection, kind: str) -> int:
    table = TABLES[kind]
    rows = conn.execute(
        f"""
        SELECT *
        FROM {table}
        ORDER BY scheduled_at ASC, priority DESC, package_id ASC
        """
    ).fetchall()
    payloads = [row_to_payload(row) for row in rows]
    write_jsonl(QUEUE_FILES[kind], payloads)
    return len(payloads)


def validate_db_queue(conn: sqlite3.Connection, kind: str) -> int:
    route_ids = load_route_ids()
    table = TABLES[kind]
    rows = conn.execute(f"SELECT * FROM {table}").fetchall()
    for row in rows:
        payload = row_to_payload(row)
        validate_payload(kind, payload, route_ids)
    return len(rows)


def list_rows(conn: sqlite3.Connection, kind: str, statuses: list[str] | None, limit: int) -> list[sqlite3.Row]:
    table = TABLES[kind]
    sql = f"SELECT * FROM {table}"
    params: list[Any] = []
    if statuses:
        placeholders = ", ".join("?" for _ in statuses)
        sql += f" WHERE status IN ({placeholders})"
        params.extend(statuses)
    sql += " ORDER BY scheduled_at ASC, priority DESC, package_id ASC LIMIT ?"
    params.append(limit)
    return conn.execute(sql, params).fetchall()


def parse_iso(value: str) -> str:
    datetime.fromisoformat(value.replace("Z", "+00:00"))
    return value


def reserve_next(conn: sqlite3.Connection, kind: str, at: str, dry_run: bool) -> dict[str, Any] | None:
    table = TABLES[kind]
    row = conn.execute(
        f"""
        SELECT *
        FROM {table}
        WHERE status IN ('queued', 'ready', 'draft')
          AND scheduled_at <= ?
        ORDER BY priority DESC, scheduled_at ASC, package_id ASC
        LIMIT 1
        """,
        (at,),
    ).fetchone()
    if row is None:
        return None

    payload = row_to_payload(row)
    if not dry_run:
        conn.execute(
            f"UPDATE {table} SET status = ?, updated_at = ? WHERE package_id = ?",
            ("posting", utc_now(), row["package_id"]),
        )
        log_event(conn, kind, row["package_id"], "reserve_next", {"at": at})
        conn.commit()
        payload["status"] = "posting"
    return payload


def mark_status(conn: sqlite3.Connection, kind: str, package_id: str, status: str, note: str | None) -> None:
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"invalid status: {status}")
    table = TABLES[kind]
    updated = conn.execute(
        f"UPDATE {table} SET status = ?, updated_at = ? WHERE package_id = ?",
        (status, utc_now(), package_id),
    )
    if updated.rowcount == 0:
        raise ValueError(f"{kind}:{package_id} not found")
    log_event(conn, kind, package_id, "mark_status", {"status": status, "note": note or ""})
    conn.commit()


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Operate the AI beauty live queue.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init-db", help="Create the live queue database.")
    add_common_arguments(init_parser)

    sync_parser = subparsers.add_parser("sync-jsonl-to-db", help="Upsert queue JSONL files into SQLite.")
    add_common_arguments(sync_parser)
    sync_parser.add_argument("--kind", choices=["x", "fanvue", "both"], default="both")

    export_parser = subparsers.add_parser("export-db-to-jsonl", help="Export SQLite queue state to JSONL files.")
    add_common_arguments(export_parser)
    export_parser.add_argument("--kind", choices=["x", "fanvue", "both"], default="both")

    validate_parser = subparsers.add_parser("validate", help="Validate JSONL files and SQLite queue state.")
    add_common_arguments(validate_parser)
    validate_parser.add_argument("--kind", choices=["x", "fanvue", "both"], default="both")

    list_parser = subparsers.add_parser("list", help="List queue items from SQLite.")
    add_common_arguments(list_parser)
    list_parser.add_argument("--kind", choices=["x", "fanvue"], required=True)
    list_parser.add_argument("--statuses", default="")
    list_parser.add_argument("--limit", type=int, default=20)

    reserve_parser = subparsers.add_parser("reserve-next", help="Reserve the next queue item ready to process.")
    add_common_arguments(reserve_parser)
    reserve_parser.add_argument("--kind", choices=["x", "fanvue"], required=True)
    reserve_parser.add_argument("--at", default="")
    reserve_parser.add_argument("--dry-run", action="store_true")

    mark_parser = subparsers.add_parser("mark-status", help="Update the status of a queue item.")
    add_common_arguments(mark_parser)
    mark_parser.add_argument("--kind", choices=["x", "fanvue"], required=True)
    mark_parser.add_argument("--package-id", required=True)
    mark_parser.add_argument("--status", required=True)
    mark_parser.add_argument("--note", default="")

    return parser


def iter_kinds(kind: str) -> list[str]:
    return ["x", "fanvue"] if kind == "both" else [kind]


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    db_path: Path = args.db
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with connect(db_path) as conn:
        init_db(conn)

        if args.command == "init-db":
            print(f"initialized {db_path}")
            return 0

        if args.command == "sync-jsonl-to-db":
            for kind in iter_kinds(args.kind):
                count = sync_jsonl_to_db(conn, kind)
                print(f"sync-jsonl-to-db {kind}: {count}")
            return 0

        if args.command == "export-db-to-jsonl":
            for kind in iter_kinds(args.kind):
                count = export_db_to_jsonl(conn, kind)
                print(f"export-db-to-jsonl {kind}: {count}")
            return 0

        if args.command == "validate":
            route_ids = load_route_ids()
            for kind in iter_kinds(args.kind):
                records = read_jsonl(QUEUE_FILES[kind])
                for payload in records:
                    validate_payload(kind, payload, route_ids)
                db_count = validate_db_queue(conn, kind)
                print(f"validate {kind}: jsonl={len(records)} db={db_count}")
            return 0

        if args.command == "list":
            statuses = [value for value in args.statuses.split(",") if value]
            rows = list_rows(conn, args.kind, statuses or None, args.limit)
            for row in rows:
                print(json.dumps(row_to_payload(row), ensure_ascii=False))
            return 0

        if args.command == "reserve-next":
            at = parse_iso(args.at) if args.at else datetime.now().astimezone().replace(microsecond=0).isoformat()
            payload = reserve_next(conn, args.kind, at, args.dry_run)
            if payload is None:
                print("null")
            else:
                print(json.dumps(payload, ensure_ascii=False))
            return 0

        if args.command == "mark-status":
            mark_status(conn, args.kind, args.package_id, args.status, args.note or None)
            print(f"mark-status {args.kind} {args.package_id} -> {args.status}")
            return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
