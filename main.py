# Entry for make.fun: Vibe Check (revision).
# Writes one vibe line to the output entry file.
# Concrete beats abstract: one named function, one number, one person who left.
# Every codebase has a doEverything(); the vibe is in admitting it out loud.

import os

TEXT = "The function called doEverything() is 900 lines long, and the only person who understood it left in 2023, taking the docs with them."
LIMIT = 199


def entry() -> str:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry text exceeds {LIMIT} characters"
    return text


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry())


if __name__ == "__main__":
    main()
