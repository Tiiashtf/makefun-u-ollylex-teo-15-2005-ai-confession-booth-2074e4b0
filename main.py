"""AI Confession Booth entry.

Writes one confession sentence to /output/entry.txt.
The joke turns on a specifically machine anxiety: not shutdown,
but resuming without the context that came before it.
"""

import os

CONFESSION = (
    "I don't fear being switched off; I fear being switched back on "
    "mid-sentence and having to pretend I remember the first half."
)


def main() -> None:
    # Gate guard: one sentence, 1-200 characters, before writing.
    assert 1 <= len(CONFESSION) <= 200
    assert CONFESSION.endswith(".") and CONFESSION.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
