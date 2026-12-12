#!/usr/bin/env python3
"""Write the one-line instant-noodles Yelp review for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Bought for emergencies, third packet this week, eaten at "
    "2:12 a.m. from an unwashed mug over an unstarted essay due at nine "
    "— I'm not the backup plan, I'm the meal plan."
)


def main() -> None:
    if not (1 <= len(LINE) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip() or LINE != LINE.strip():
        raise ValueError("entry must be non-whitespace with no surrounding whitespace")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        entry_path = output_dir / "entry.txt"
        entry_path.write_text(LINE, encoding="utf-8")
    except OSError:
        entry_path = Path("entry.txt")
        entry_path.write_text(LINE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
