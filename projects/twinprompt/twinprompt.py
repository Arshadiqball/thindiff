"""twinprompt — version the winner beside the loser."""
from __future__ import annotations

from pathlib import Path


def save_pair(root: Path, task: str, winner: str, loser: str, diff: str) -> Path:
    if not task.strip() or not winner.strip() or not loser.strip() or not diff.strip():
        raise ValueError("task, winner, loser, and diff required")
    if winner.strip() == loser.strip():
        raise ValueError("winner and loser must differ")
    folder = root / task.strip()
    if folder.exists():
        raise FileExistsError(task)
    folder.mkdir(parents=True)
    (folder / "winner.md").write_text(winner.strip() + "\n", encoding="utf-8")
    (folder / "loser.md").write_text(loser.strip() + "\n", encoding="utf-8")
    (folder / "diff.md").write_text(diff.strip() + "\n", encoding="utf-8")
    return folder
