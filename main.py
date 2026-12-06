"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt.

Fully deterministic: no randomness, no wall-clock, no network, no
environment secrets. The joke is a fixed literal chosen at build time.
"""

import os

JOKE = (
    "HR said my attitude was a problem, so I forwarded the complaint "
    "to myself and marked it resolved."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 199, f"joke is {len(text)} chars, must be 1-199"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
