#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

Candidate selection: drafted about ten openings/lessons (position sizing,
test transactions, seed-phrase safety, influencer FOMO, leverage, panic
selling, having no exit plan, and chasing a loss). Chose the revenge-trade
lesson because it names the exact urge a beginner feels in the first hours
after a loss, gives one concrete thing to do instead (close the app, sleep,
write down what was actually known), and lets the letter stay warm rather
than turning into a list of trading tips. The 2 a.m. chart-refreshing scene
is the concrete feeling; "don't pay twice to avoid feeling it" is the turn.
"""
import os
import sys

LETTER = """Hey,

I know that sick, hollow feeling \u2014 refreshing the chart at 2 a.m., half hoping it undoes itself, half ashamed you believed a stranger's green candle. I've sat there too. It doesn't make you foolish; it makes you new.

Here's the one thing I wish someone had told me: don't try to win it back tonight. That urge isn't a plan, it's the loss asking for company. Close the app, eat something, sleep. Tomorrow, write down what you actually knew before you bought \u2014 not what you hoped \u2014 and start again smaller than your pride wants.

You paid for a lesson. Don't pay twice to avoid feeling it.

I'm here. We'll look together when you're ready.

\u2014 a friend who's been there"""


def validate(text: str) -> None:
    """Gate guard: 1-700 characters, not only whitespace.

    Multi-line text is allowed (this is a letter); only length and
    blankness are checked.
    """
    if not text.strip():
        raise ValueError("letter is blank")
    if not 1 <= len(text) <= 700:
        raise ValueError(f"letter is {len(text)} characters, gate is 1-700")
    if text != text.strip():
        raise ValueError("letter has leading/trailing whitespace")


def main() -> int:
    try:
        validate(LETTER)
    except ValueError as exc:
        print(f"guard: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
