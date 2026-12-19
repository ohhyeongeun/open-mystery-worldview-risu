#!/usr/bin/env python3
"""Validate RisuAI / Character Card v2 lorebook and starter card hygiene."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
LOREBOOK_PATH = REPO_ROOT / "risuai" / "lorebook.json"
CHARACTER_PATH = REPO_ROOT / "risuai" / "character_starter.json"

REQUIRED_ENTRY_KEYS = ("keys", "comment", "content", "insertion_order", "enabled")

FORBIDDEN_PATTERNS = [
    (re.compile(r"\[(?:오전|오후)\s*\d{1,2}:\d{2}\]"), "KakaoTalk timestamp"),
    (re.compile(r"01[016789]-\d{3,4}-\d{4}"), "Korean mobile phone number"),
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "email address"),
    (re.compile(r"Untitled\s*[23]\.png", re.IGNORECASE), "corrupted PNG reference"),
    (re.compile(r"\uFFFD"), "Unicode replacement character"),
    (re.compile(r"자살|통매음|고소\s*ㅅㄱ|허접♡|병신"), "scrubbed raw chat remark"),
]


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def check_text_hygiene(label: str, text: str) -> list[str]:
    issues: list[str] = []
    for pattern, reason in FORBIDDEN_PATTERNS:
        if pattern.search(text):
            issues.append(f"{label}: matched forbidden pattern ({reason})")
    return issues


def validate_lorebook(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["Lorebook root must be a JSON object"]
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        return ["Lorebook 'entries' must be a non-empty list"]

    seen_ids: set[Any] = set()
    for idx, entry in enumerate(entries):
        prefix = f"entries[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix}: entry must be an object")
            continue

        for req in REQUIRED_ENTRY_KEYS:
            if req not in entry:
                errors.append(f"{prefix}: missing required key '{req}'")

        entry_id = entry.get("id")
        if entry_id is not None:
            if entry_id in seen_ids:
                errors.append(f"{prefix}: duplicate id {entry_id!r}")
            seen_ids.add(entry_id)

        keys = entry.get("keys")
        if not isinstance(keys, list) or not keys or any(not isinstance(k, str) or not k.strip() for k in keys):
            errors.append(f"{prefix}: 'keys' must be a non-empty list of non-empty strings")

        comment = entry.get("comment")
        if not isinstance(comment, str) or not comment.strip():
            errors.append(f"{prefix}: 'comment' must be a non-empty string")
        else:
            errors.extend(check_text_hygiene(f"{prefix}.comment", comment))

        content = entry.get("content")
        if not isinstance(content, str) or not content.strip():
            errors.append(f"{prefix}: 'content' must be a non-empty string")
        else:
            errors.extend(check_text_hygiene(f"{prefix}.content", content))

        order = entry.get("insertion_order")
        if not isinstance(order, int) or isinstance(order, bool):
            errors.append(f"{prefix}: 'insertion_order' must be an integer")

        enabled = entry.get("enabled")
        if not isinstance(enabled, bool):
            errors.append(f"{prefix}: 'enabled' must be a boolean")

    return errors


def validate_character_card(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if data.get("spec") != "chara_card_v2":
        errors.append("character_starter: spec must be 'chara_card_v2'")
    if data.get("spec_version") != "2.0":
        errors.append("character_starter: spec_version must be '2.0'")
    card_data = data.get("data")
    if not isinstance(card_data, dict):
        return errors + ["character_starter: missing 'data' object"]
    for field in ("name", "description", "personality", "scenario", "first_mes"):
        val = card_data.get(field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"character_starter.data.{field}: must be a non-empty string")
        else:
            errors.extend(check_text_hygiene(f"character_starter.data.{field}", val))
    if "character_book" in card_data:
        errors.extend(validate_lorebook(card_data["character_book"]))
    return errors


def validate_worldbuilding_markdown() -> list[str]:
    errors: list[str] = []
    wb_dir = REPO_ROOT / "worldbuilding"
    if not wb_dir.exists():
        return ["worldbuilding/ directory is missing"]
    for md in sorted(wb_dir.rglob("*.md")):
        rel = md.relative_to(REPO_ROOT).as_posix()
        txt = md.read_text(encoding="utf-8")
        if not txt.strip():
            errors.append(f"{rel}: empty markdown file")
        errors.extend(check_text_hygiene(rel, txt))
    return errors


def main() -> int:
    lorebook = load_json(LOREBOOK_PATH)
    character = load_json(CHARACTER_PATH)
    errors = []
    errors.extend(validate_lorebook(lorebook))
    errors.extend(validate_character_card(character))
    errors.extend(validate_worldbuilding_markdown())

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(lorebook['entries'])} lorebook entries, "
        f"valid chara_card_v2 starter, clean worldbuilding markdown."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
