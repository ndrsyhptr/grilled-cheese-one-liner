#!/usr/bin/env python3
"""Emit the one-line grilled cheese recipe for the make.fun bounty harness."""

import os
import sys
from pathlib import Path

RECIPE = "Mayo the outside of sourdough, fill with grated sharp cheddar and low-moisture mozzarella tossed with a pinch of mustard powder, cook in butter on low heat, lid on 4 min, lid off 2 min to crisp."


def resolve_output_directory() -> Path:
    """Honor the harness output override, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def emit_recipe(destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    entry_file = destination / "entry.txt"
    entry_file.write_text(RECIPE, encoding="utf-8")
    entry_file.chmod(0o644)
    print(RECIPE, end="\n", flush=True)
    return entry_file


def main() -> int:
    written = emit_recipe(resolve_output_directory())
    return 0 if written.is_file() else 1


if __name__ == "__main__":
    sys.exit(main())
