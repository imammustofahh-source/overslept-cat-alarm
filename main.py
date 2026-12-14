"""Funniest excuse for oversleeping: the phone alarm rang underneath a
sleeping cat, who absorbed it like a furry snooze button with seniority.
One concrete scene, a specific time and cat weight, and the comparison
to the owner's own snoozing skill is the turn in the last words.
"""
import os
from pathlib import Path

LINE = "My 6:30 alarm rang under 5 kilos of sleeping cat, and he snoozed it better than I ever could."
CAP = 120


def validate() -> None:
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    for anchor in ("6:30", "5 kilos", "cat", "snoozed"):
        assert anchor in LINE, f"missing anchor: {anchor}"
    assert LINE.endswith("than I ever could."), "closing turn must land last"


def emit() -> None:
    validate()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars -> {out}")


if __name__ == "__main__":
    emit()
