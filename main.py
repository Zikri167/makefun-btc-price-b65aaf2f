import os

TEXT = (
    "Binance BTC/USDT close 00:00 UTC 7 Dec 2026: $44,688. "
    "40833 low held twice, 3.8B liquidated, scare debunked: "
    "weekend short-covering caps at 38.2% retracement supply."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
