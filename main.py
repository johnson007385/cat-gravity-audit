"""Write the cat's one-line excuse to /output/entry.txt."""

import os

ENTRY = "I didn't knock your vase over. I ran a gravity audit, and it failed inspection. Case closed.\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
