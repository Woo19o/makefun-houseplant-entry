"""Write the finished houseplant performance review to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Annual review: You give my leaves a rosewater facial every morning and tell my roots, 'Tomorrow.' "
    "It's been tomorrow since October. I am a fern, not a diffuser. "
    "Rating: exfoliated, not hydrated."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
