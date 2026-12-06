"""Call the Bitcoin number: one definite price call for 00:00 UTC on 8 December 2026.

The program holds several candidate calls, each pairing a Bitcoin price
number with one sentence of causal reasoning, picks one as FINAL, checks it
against the gate (UTF-8 text, one line, 1 to 280 characters, not only white
space), and writes it to /output/entry.txt. Standard library only, fully
deterministic: every run writes the same bytes.
"""

CANDIDATES = [
    "Bitcoin will trade at $46,850 at 00:00 UTC on 8 December 2026 because short covering after $4.34 billion of mostly long liquidations lifts it 5.9% from Sunday's $44,235, while Monday ETF selling and hedging for a 25-basis-point hike at the 9 December FOMC cap it below $48,000.",
    "Bitcoin will trade at $41,150 at 00:00 UTC on 8 December 2026 because Monday spot ETF outflows extend the $5.24 billion 13-session streak to 4 December, breaking $42,000 and pulling price back toward the $40,833 low printed on 5 December.",
    "Bitcoin will trade at $44,600 at 00:00 UTC on 8 December 2026 because short covering after negative funding offsets continued ETF selling, leaving price pinned between $42,000 support and $45,500 resistance while traders wait for the 9 December FOMC dot plot.",
    "Bitcoin will trade at $49,200 at 00:00 UTC on 8 December 2026 because crowded shorts built after $3.71 billion of long liquidations squeeze through the $45,500 stop cluster, with a 25-basis-point FOMC hike already 90% priced in Fed funds futures.",
    "Bitcoin will trade at $38,900 at 00:00 UTC on 8 December 2026 because a break below the $40,833 low from 5 December triggers the next liquidation cascade toward $38,000 support as ETF redemptions and post-quantum headlines keep dip buyers sidelined.",
    "Bitcoin will trade at $47,400 at 00:00 UTC on 8 December 2026 because the 2 December post-quantum cryptography panic fades over the weekend, letting spot bids reclaim $45,500 and carry price 7.2% above $44,235 before the FOMC meeting opens.",
    "Bitcoin will trade at $43,100 at 00:00 UTC on 8 December 2026 because Asian selling on Monday follows Friday's record $5 billion of realized losses, dragging price 2.6% below $44,235 even as oversold buyers defend the $42,000 level.",
]

FINAL = CANDIDATES[0]


def check(text):
    """Raise ValueError unless text passes the entry gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    text.encode("utf-8")
    return True


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must be one of CANDIDATES")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(FINAL)
        written = "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(FINAL)
        written = "./entry.txt"
    print(written)
    print(len(FINAL))
    print(FINAL)


if __name__ == "__main__":
    main()
