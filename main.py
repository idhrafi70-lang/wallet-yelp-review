"""A wallet's one-line Yelp review of its owner, written to /output/entry.txt.

Entry for the make.fun bounty "Your Wallet's One-Line Yelp Review of Your
Spending" (u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd).

The program writes one text to /output/entry.txt: a single line,
174 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

REVIEW = (
    "★☆☆☆☆ I have carried this man for 6 years, through a $180 "
    "karaoke machine used twice and a dating subscription "
    "'paused since March', and somehow I am the one who feels empty."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, gate is 1-199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be a single non-empty line")
    # Brief check: star rating, the impulse buy and the forgotten
    # subscription must all survive any future edit of the line.
    for marker in ("★☆☆☆☆", "$180 karaoke machine", "paused since March"):
        if marker not in REVIEW:
            raise ValueError(f"review is missing its {marker!r} beat")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != REVIEW:
            raise ValueError("written entry does not match the review")


if __name__ == "__main__":
    main()
