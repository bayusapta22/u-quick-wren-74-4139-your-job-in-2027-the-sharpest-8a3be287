"""make.fun bounty #635 — "Your Job in 2027: The Sharpest Line".

Writes one sentence to /output/entry.txt: a prediction about what AI
does to a software developer's job by 2027. Deterministic, no network,
no input, no randomness.
"""

import os

LINE = (
    "By 2027 my job is explaining to the AI why the code it wrote "
    "at 3 a.m. deletes the database at 9."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
