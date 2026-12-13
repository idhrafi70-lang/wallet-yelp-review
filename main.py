"""A wallet's one-line Yelp review of its owner, written to /output/entry.txt.

Entry for the make.fun bounty "Your Wallet's One-Line Yelp Review of Your
Spending" (u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd).

The program writes one text to /output/entry.txt: a single line,
154 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

REVIEW = (
    "★☆☆☆☆ Would not be owned again: I funded a $63 burrito blanket "
    "at 1:47 a.m. and 11 months of Duolingo stuck on 'hola', "
    "then he asked me where it all went."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-199 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review is {len(REVIEW)} chars, gate is 1-199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be a single non-empty line")
    # Brief check: star rating, the 1:47 a.m. impulse buy and the named
    # subscription must all survive any future edit of the line.
    for marker in ("★☆☆☆☆", "1:47 a.m.", "Duolingo"):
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
