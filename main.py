"""Emit one deterministic codebase roast about unsafe payment retries."""

import os
from pathlib import Path


LINE = "My repo's chargeCard() retries every timeout with a new payment ID, so fault tolerance is measured in the customer's credit limit."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    written_text = output_path.read_text(encoding="utf-8")
    assert written_text == LINE + "\n"
    assert 1 <= len(written_text.removesuffix("\n")) <= 180


if __name__ == "__main__":
    main()
