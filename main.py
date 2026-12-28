import os
from pathlib import Path

ENTRY = (
    "Simmer 500g chicken wings, ginger, garlic in 1L water 40 min, strain, "
    "season with 2 tbsp soy and 1 tbsp miso, boil ramen 90 seconds, "
    "top with jammy egg, scallions, chili oil and torched miso butter."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
