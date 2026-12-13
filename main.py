"""One-line Yelp review, written by a worn-out wallet about its owner.

Revision note: the grievances are now listed separately and joined into
the review, which makes it obvious if an edit ever drops one. A wallet
is the one witness present for every purchase, so each grievance is a
specific only it would know -- the 2 a.m. air fryer, the meditation app
billed since March and never opened -- before the closing insult of
being called "the budget" by the person doing the spending.
"""

from pathlib import Path

# Gate for this bounty: UTF-8 text, 1..199 characters, not only whitespace.
LIMIT = 199
DESTINATION = Path("/output/entry.txt")

STARS = "★☆☆☆☆"
GRIEVANCES = [
    "He ordered an $89 air fryer at 2 a.m.",
    "still pays for a meditation app unopened since March",
    "calls me 'the budget'",
]
PUNCHLINE = "I'm not a budget, I'm evidence"

LINE = f"{STARS} {GRIEVANCES[0]}, {GRIEVANCES[1]}, and {GRIEVANCES[2]} — {PUNCHLINE}."


def validate(text: str) -> None:
    """Fail loudly if the line breaks the gate or loses its specifics."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry runs {len(text)} chars, over the {LIMIT} limit")
    if any(mark in text for mark in ("\n", "\r")):
        raise ValueError("entry must stay on one line")
    if text != text.strip():
        raise ValueError("entry has stray leading/trailing whitespace")
    rating = text.split(" ", 1)[0]
    if len(rating) != 5 or rating.count("★") != 1:
        raise ValueError(f"expected a one-star rating up front, got {rating!r}")
    # Wallet-only specifics: a price, an hour, and a month it remembers.
    for detail in ("$89", "2 a.m.", "since March", "'the budget'"):
        if detail not in text:
            raise ValueError(f"missing wallet-specific detail: {detail}")
    if not text.endswith("evidence."):
        raise ValueError("the punchline must close the review")
    text.encode("utf-8")  # gate reads the file as UTF-8


def main() -> None:
    validate(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE, encoding="utf-8")

    saved = DESTINATION.read_text(encoding="utf-8")
    validate(saved)
    if saved != LINE:
        raise ValueError("saved entry differs from the intended line")
    print(f"saved {len(saved)}/{LIMIT} chars to {DESTINATION}")
    print(saved)


if __name__ == "__main__":
    main()
