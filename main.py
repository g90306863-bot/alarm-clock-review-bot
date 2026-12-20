import os
from pathlib import Path


REVIEW = "Four stars: snooze is a 9-minute contract; at 6:30, I keep renewing against legal advice."


def main() -> None:
    # Input is intentionally unused; retain the documented default for callers.
    os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
