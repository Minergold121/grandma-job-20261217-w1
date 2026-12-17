"""Explain cloud engineering at grandma's kitchen table."""

from pathlib import Path

EXPLANATION = (
    "Grandma, I'm a cloud engineer: I fix the invisible filing cabinets "
    "where everyone's photos live, mostly by turning them off and on."
)


def check_sentence() -> str:
    assert EXPLANATION.endswith(".")
    assert len(EXPLANATION.split()) <= 25
    assert len(EXPLANATION) <= 200
    assert "Grandma" in EXPLANATION
    return EXPLANATION


def save_for_grandma() -> None:
    note = Path("/output/entry.txt")
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_text(check_sentence(), encoding="utf-8")


if __name__ == "__main__":
    save_for_grandma()
