"""Emit the late-excuse entry line to the output directory."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm 23 minutes late; a goose with a badge stopped me, "
    "and I saluted before asking questions."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def check_excuse(text: str) -> None:
    """Guard the gate rules: one line, between 1 and 200 characters."""
    assert "\n" not in text and "\r" not in text, "excuse must be one line"
    assert 1 <= len(text) <= 200, f"excuse length out of range: {len(text)}"


def main() -> None:
    check_excuse(EXCUSE)
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
