"""Enough Power to Die Dramatically -- a phone at 3% speaks.

Writes exactly one sentence (109 characters, inside the 1-140
gate) to /output/entry.txt, in the phone's own first-person
voice as its battery dies. Revised after a local run verified
the sentence at 109 characters.
"""

import os

LINE = (
    "I'm at 3%: enough power to die dramatically, not enough "
    "to survive you opening 47 tabs looking for a charger."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 140 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be one trimmed line of 1-140 chars")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
