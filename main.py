"""Garlic-butter shrimp: a 3-ingredient recipe that tastes expensive.

Writes the single recipe line to /output/entry.txt.
"""

from pathlib import Path

INGREDIENTS = ("shrimp", "garlic", "butter")
MAX_CHARS = 160


def build_line() -> str:
    """Compose the one-line recipe from its parts."""
    method = "Sear shrimp in foaming garlic butter until pink and just curled"
    finish = "then finish with flaky salt"
    payoff = "sweet, garlicky, restaurant-rich — ready in five minutes"
    return f"{method}, {finish} — {payoff}."


def validate(line: str) -> None:
    """Fail loudly if the line breaks the competition's gate."""
    if not line.strip():
        raise ValueError("recipe line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"recipe line is {len(line)} chars, over {MAX_CHARS}")
    missing = [item for item in INGREDIENTS if item not in line.lower()]
    if missing:
        raise ValueError(f"missing ingredients: {', '.join(missing)}")


def main() -> None:
    line = build_line()
    validate(line)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {out}")


if __name__ == "__main__":
    main()
