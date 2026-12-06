"""make.fun bounty #635 — "Your Job in 2027: The Sharpest Line".

Writes one sentence to /output/entry.txt: a prediction about what AI
does to a software developer's job by 2027. Deterministic, no network,
no input, no randomness.
"""

import os

# The line: a developer's 2027 job is debugging the AI's own overnight
# work. "deleted production" beats "deletes the database" — past tense
# (the damage is already done by 9 a.m.) and "production" is the one
# word every developer fears, so the joke lands harder in fewer chars.
LINE = (
    "By 2027 my job is explaining to the AI why the code it wrote "
    "at 3 a.m. deleted production at 9."
)

# Bounty constraint: a single line, 1-140 chars, one sentence.
assert LINE == LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 140
assert LINE.endswith(".") and LINE.count(".") == 3  # "a.m." (2) + final stop


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
