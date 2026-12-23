"""A text from the empty mug; entry.txt when an output dir is set."""

import os
from pathlib import Path

MESSAGE = (
    "hi. it's your mug. i've been empty since 11 and i just watched you "
    "drink water from a bottle like i don't exist. refill me and we're even."
)


def main() -> None:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(chosen) if chosen else Path("/output")
    if chosen or target.is_dir():
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")
    else:
        print(MESSAGE)


if __name__ == "__main__":
    main()
