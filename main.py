#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — one-line horoscope for a crypto wallet.

Writes the final horoscope line to /output/entry.txt (or ./output/entry.txt
when /output is not writable, e.g. local testing).
Standard library only.

Chosen device: device 6, quoted dialogue. The line opens with the stars
speaking a classic horoscope promise ("A stranger will change your fortune
next week") and then the narrator undercuts it with the reveal — the
"stranger" is the exchange's withdrawal fee. That misdirection-plus-reveal
structure is why it won the pairwise tournament 3-0: it is the line you
would repeat to a friend, the laugh comes first, and the punchline is
painfully true for any degen who has watched a fee eat a small balance.
The runner-up (candidate A, measured $0.03 gain / $0.04 gas) was strong
but flatter — a one-note observation where this line has a setup and a
payoff. Specificity matters: "the exchange's" stays in because it names
the exact painful truth; the tighter variants that dropped it lost.
"""

import os

ENTRY = (
    "'A stranger will change your fortune next week,' the stars said. "
    "It was the exchange's withdrawal fee."
)


def verify_entry(text: str) -> str:
    """Gate-check one candidate line against the bounty limits.

    Returns the stripped text unchanged when it passes; raises
    AssertionError on any gate violation (length, word count, or a
    stray newline).
    """
    text = text.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars"
    assert len(text.split()) <= 20, f"entry is {len(text.split())} words"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    text = verify_entry(ENTRY)
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {path} ({len(text)} chars, {len(text.split())} words)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
