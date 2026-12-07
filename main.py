#!/usr/bin/env python3
"""Write the houseplant's one-line performance review to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Rating: needs improvement — apology floods, week-long droughts, "
    'rotated for your guests, then praised as "thriving." I\'m not thriving; '
    "I'm enduring management."
)


def main() -> int:
    if "\n" in LINE or len(LINE) > 199:
        raise ValueError(f"Entry must be one line of at most 199 chars; got {len(LINE)}.")
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
