"""Deterministic one-number Bitcoin call for the make.fun entry."""

from pathlib import Path


CALL = "$44,060 \u2014 Binance BTC/USDT close at 00:00 UTC on 7 Dec 2026."
REASON = (
    "Weekend options pin price to the $44,000 max-pain strike after the "
    "$40,833 double bottom flushed $3.8B in longs, turned funding negative "
    "and drained volatility, so dealer hedges hold the close."
)
ENTRY = f"{CALL} {REASON}"


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")

    try:
        Path(__file__).with_name("entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
