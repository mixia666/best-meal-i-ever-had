#!/usr/bin/env python3
"""The Best Meal You Ever Had — one sentence, written to /output/entry.txt."""
import os

SENTENCE = (
    "The best meal I ever had was Grandma's burnt-edged tomato eggs, "
    "scooped straight from her wok at midnight, soy steam in my eyes, "
    "the last night she still knew my name."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
