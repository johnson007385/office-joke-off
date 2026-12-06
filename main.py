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

# The grader may point the entry at a different output directory via
# MAKEFUN_OUTPUT_DIR; honour it, defaulting to /output as before.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = JOKE.strip()
    # Explicit raises, not asserts: asserts are stripped when Python runs
    # with -O, so a gate check written as assert can silently vanish at
    # grade time; raising ValueError survives.
    if not 1 <= len(text) <= 199:
        raise ValueError(f"joke is {len(text)} chars, must be 1-199")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
