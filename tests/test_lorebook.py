from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_lorebook as vl  # noqa: E402


def test_lorebook_schema_and_hygiene():
    lorebook = vl.load_json(vl.LOREBOOK_PATH)
    errors = vl.validate_lorebook(lorebook)
    assert errors == [], f"Lorebook errors: {errors}"
    assert len(lorebook["entries"]) >= 15


def test_required_lorebook_keywords_present():
    lorebook = vl.load_json(vl.LOREBOOK_PATH)
    all_keys = {k for entry in lorebook["entries"] for k in entry["keys"]}
    expected = {"고대", "근미래", "미래", "툼루미아", "이안", "베른", "리슈머", "이사도라", "이사야", "레아", "데스먼", "라이다이"}
    missing = expected - all_keys
    assert not missing, f"Missing expected keywords: {missing}"


def test_character_starter_card_valid():
    card = vl.load_json(vl.CHARACTER_PATH)
    errors = vl.validate_character_card(card)
    assert errors == [], f"Character card errors: {errors}"


def test_worldbuilding_markdown_clean():
    errors = vl.validate_worldbuilding_markdown()
    assert errors == [], f"Markdown hygiene errors: {errors}"
