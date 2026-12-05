import os

TEXT = (
    "BTC/USDT close 00:00 UTC 7 Dec 2026: $44,688. "
    "The double-tested 40833 low, 3.8B of liquidations and the debunked scare "
    "fuel weekend short-covering to the 38.2% flush-leg retracement."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
