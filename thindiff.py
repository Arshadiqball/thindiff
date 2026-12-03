"""A prompt pair is kept only when the diff names both the winner and the loser."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['twinprompt']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import twinprompt

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, diff):
    root = Path(directory) / "pairs"
    folder = twinprompt.save_pair(root, "lease", "March", "June", diff)
    text = (folder / "diff.md").read_text(encoding="utf-8")
    if "March" not in text or "June" not in text:
        return _refuse("diff incomplete")
    return _keep(directory, "March")
