"""Santa's Late Delivery Excuse — one line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — I got wedged in your chimney, and your cat "
    "charged me three treats to pull me out."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
