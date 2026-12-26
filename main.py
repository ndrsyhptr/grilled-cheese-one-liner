import os
from pathlib import Path

RECIPE = (
    "Mayo the outside of sourdough, fill with grated sharp cheddar and "
    "low-moisture mozzarella tossed with a pinch of mustard powder, cook "
    "in butter on low heat, lid on 4 min, lid off 2 min to crisp."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(RECIPE, encoding="utf-8")
    entry.chmod(0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
