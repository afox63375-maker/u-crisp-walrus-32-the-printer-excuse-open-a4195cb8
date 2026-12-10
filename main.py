#!/usr/bin/env python3
"""The Printer Excuse Open — one blurted-out line, written to entry.txt."""

import os
from pathlib import Path

# Past tense for the trivial job makes it evidence, not a hypothetical:
# the machine demonstrably works — just never for the urgent page.
EXCUSE = (
    "Oh sure, you printed 200 flyers for a bake sale nobody asked for, "
    "but my one-page contract due in ten minutes is a hostage negotiation."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
