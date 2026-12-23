"""Empty-mug text entry; writes entry.txt for the judge."""

import os

TEXT = "hi. it's your mug. i've been empty since 11 and i just watched you drink water from a bottle like i don't exist. refill me and we're even."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and os.path.isdir("/output"):
        out_dir = "/output"
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
