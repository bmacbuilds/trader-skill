#!/usr/bin/env python3
"""Builds a Trader release's five files from this commit, the way they were made by hand up to 2.4.1.

    python3 tools/release/build_release.py OUT_DIR

OUT_DIR/assets gets the chat edition (chat_edition_front.md, then chatgpt/README.md) as trader.zip and
trader-<version>.zip, the same page as trader-skill.md, skill.json (its checksum, for the free-skills pages) and
trader-claude-app.zip (build_claude_app_zip.py). OUT_DIR gets version.txt, and title.txt and notes.md from
.github/RELEASE-NOTES.md. Stdlib only. It reads this repository, uses no network, and stops when the notes or an
address name another release.
"""
from __future__ import annotations

import hashlib
import io
import json
import pathlib
import re
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
FRONT = pathlib.Path(__file__).with_name("chat_edition_front.md")
ZIP_TIME = (2026, 1, 1, 0, 0, 0)


def version() -> str:
    text = (ROOT / "src" / "traderos" / "__init__.py").read_text("utf-8")
    found = re.search(r'^__version__ = "([^"]+)"$', text, re.MULTILINE)
    if not found:
        raise SystemExit("no __version__ in src/traderos/__init__.py")
    return found.group(1)


def chat_edition() -> bytes:
    """One skill file: its frontmatter, then the chat edition's page, byte for byte."""
    page = ROOT / "chatgpt" / "README.md"
    if not page.exists():                       # the development repository keeps it in storefront/
        page = ROOT / "storefront" / "chatgpt" / "README.md"
    return FRONT.read_bytes() + page.read_bytes()


def chat_zip(skill: bytes) -> bytes:
    info = zipfile.ZipInfo("trader/SKILL.md", date_time=ZIP_TIME)
    info.external_attr = 0o644 << 16            # stored, not deflated: the file every release up to 2.4.1 carried
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
        z.writestr(info, skill)
    return out.getvalue()


def notes(v: str) -> tuple[str, str]:
    lines = (ROOT / ".github" / "RELEASE-NOTES.md").read_text("utf-8").splitlines()
    title = f"# Trader {v}"
    if title not in lines:
        raise SystemExit(f".github/RELEASE-NOTES.md has no section for {v}")
    start = lines.index(title)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("# ")), len(lines))
    return title[2:], "\n".join(lines[start + 1:end]).strip()


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        raise SystemExit(__doc__)
    v, out = version(), pathlib.Path(argv[0])
    title, body = notes(v)
    skill = chat_edition()
    others = set(re.findall(rb"/(?:tree|blob|download)/v(\d+\.\d+\.\d+)/", skill)) - {v.encode()}
    if others:
        raise SystemExit(f"the chat edition names another release: {sorted(others)}")
    assets = out / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("trader.zip", f"trader-{v}.zip"):
        (assets / name).write_bytes(chat_zip(skill))
    (assets / "trader-skill.md").write_bytes(skill)
    meta = {"id": "trader", "version": v, "tag": f"v{v}", "filename": "trader-skill.md",
            "sha256": hashlib.sha256(skill).hexdigest()}
    (assets / "skill.json").write_text(json.dumps(meta) + "\n", "utf-8")
    subprocess.run([sys.executable, str(ROOT / "tools" / "release" / "build_claude_app_zip.py"),
                    "--out", str(assets / "trader-claude-app.zip")], check=True, stdout=subprocess.DEVNULL)
    (out / "version.txt").write_text(v + "\n", "utf-8")
    (out / "title.txt").write_text(title + "\n", "utf-8")
    (out / "notes.md").write_text(body + "\n", "utf-8")
    print(f"Trader {v}: " + ", ".join(sorted(p.name for p in assets.iterdir())))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
