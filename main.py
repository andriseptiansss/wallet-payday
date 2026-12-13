#!/usr/bin/env python3
"""Your Wallet the Day After Payday entry."""
import os
from pathlib import Path

TEXT = (
    "payday me ordered the Rp87k ramen without checking the menu price. "
    "today i'm counting coins at Indomaret for a Rp3,500 Aqua, telling "
    "the cashier exact change is just how i like it."
)
MAX_CHARS = 200


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
