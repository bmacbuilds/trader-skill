"""Every address to Trader's own instructions names this release, never main (Skill Lab's release check, which
Trader joined on 11-29): an AI that follows one must read the same release's instructions as the files it came with.
The installer is the exception: install.sh downloads its own release, named by its TAG."""
from __future__ import annotations

import pathlib
import re

import traderos

INSTALLERS = ("install.sh", "uninstall.sh")
ROOT = pathlib.Path(__file__).resolve().parents[2]
FRONT = ROOT / "storefront" if (ROOT / "storefront").is_dir() else ROOT
ADDRESS = re.compile(r"(?:raw\.githubusercontent\.com/bmacbuilds/trader-skill|github\.com/bmacbuilds/trader-skill/"
                     r"(?:blob|tree|raw))/([^/\s`)\]]+)/([^\s`)\]>\"']*)")


def test_every_instruction_address_names_this_release():
    pages = [p for p in sorted(FRONT.rglob("*.md")) if ".git" not in p.parts]
    assert pages
    wrong = [(p.relative_to(ROOT).as_posix(), ref, target) for p in pages
             for ref, target in ADDRESS.findall(p.read_text(encoding="utf-8"))
             if ref != f"v{traderos.__version__}" and not target.rstrip(".,;:").endswith(INSTALLERS)]
    assert wrong == []
