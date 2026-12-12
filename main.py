"""Session Expired V3: one line, at most 199 characters.

The notice, rewritten so the sting lands on the final words:
the site deletes your work, then demands you prove your humanity
by reproducing it from memory.
"""

import os

LINE = (
    "Session expired. Prove you're not a robot by retyping the "
    "2,400 words we just deleted, from memory, like a human."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-199 characters, not only white space.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
