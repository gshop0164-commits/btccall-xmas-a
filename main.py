"""Write the Christmas Day 2026 Bitcoin forecast to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Bitcoin enters December trading in the high-$80,000s, consolidating after "
    "the April 2024 halving cut new supply to 450 BTC a day. Spot ETFs remain "
    "the marginal buyer: cumulative net inflows passed $50bn in 2025, and even "
    "modest December inflows of $1-2bn would absorb weeks of miner supply. "
    "Exchange balances sit near multi-year lows, so sell-side depth is thin. "
    "The main drag is macro: sticky US inflation keeps real rates high, and a "
    "December Fed hold would cap risk appetite. Funding rates are neutral, not "
    "euphoric, and the 26 December options expiry may add a brief volatility "
    "spike without changing the trend. "
    "Call: $118,000 on Christmas Day 2026, range $105,000-$128,000, "
    "confidence 55%. Wrong if ETFs see two straight weeks of net outflows "
    "or BTC closes below $78,000."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
