"""tools/release/build_release.py makes the five files a Trader release carries, and refuses a half-changed version."""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import zipfile

import traderos

ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD = ROOT / "tools" / "release" / "build_release.py"
CHAT = ROOT / ("storefront/chatgpt" if (ROOT / "storefront").is_dir() else "chatgpt") / "README.md"
V = traderos.__version__


def test_it_makes_the_five_files_from_this_commit(tmp_path: pathlib.Path) -> None:
    subprocess.run([sys.executable, str(BUILD), str(tmp_path)], check=True, capture_output=True)
    assets = tmp_path / "assets"
    names = {"skill.json", "trader-claude-app.zip", "trader-skill.md", "trader.zip", f"trader-{V}.zip"}
    assert {p.name for p in assets.iterdir()} == names
    skill = (assets / "trader-skill.md").read_bytes()
    assert skill.startswith(b"---\nname: trader\n") and skill.endswith(CHAT.read_bytes())
    assert (assets / "trader.zip").read_bytes() == (assets / f"trader-{V}.zip").read_bytes()
    with zipfile.ZipFile(assets / "trader.zip") as z:
        assert z.namelist() == ["trader/SKILL.md"] and z.read("trader/SKILL.md") == skill
    meta = json.loads((assets / "skill.json").read_text("utf-8"))
    assert meta == {"id": "trader", "version": V, "tag": f"v{V}", "filename": "trader-skill.md",
                    "sha256": hashlib.sha256(skill).hexdigest()}
    assert (tmp_path / "title.txt").read_text("utf-8") == f"Trader {V}\n"


def test_the_ai_bio_lines_are_in_the_chat_edition_only() -> None:
    """The plugin and the engine's skill name only Trader's own repository (tests/skill/test_skill.py)."""
    lines = CHAT.read_text("utf-8")
    assert lines.count("Claim your name on AI Bio.") == 1 and "never bring the subject up yourself" in lines
    for folder in (".claude", "claude-plugin", "tools/release/claude_app"):
        assert not [p for p in (ROOT / folder).rglob("*.md") if "aibio" in p.read_text("utf-8").lower()], folder
