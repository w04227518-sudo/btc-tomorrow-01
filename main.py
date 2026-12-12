"""Write the one-line BTC close call for tomorrow.

The call was set on 2026-12-12 with BTC near $47,549: a modest
weekend recovery to $48,150, driven by persistent spot ETF demand
even after the hot core-CPI print knocked price off $50,000.
"""

from pathlib import Path

CALL = (
    "BTC will close tomorrow at $48,150 as $339.9M in Dec 10 spot ETF "
    "inflows, a fourth straight day, absorbs post-CPI selling and "
    "squeezes shorts this weekend."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, len(CALL)
    assert CALL.endswith(".") and CALL.count(".") >= 1
    assert "$48,150" in CALL and "ETF" in CALL
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")
    print(CALL)
    print(f"characters: {len(CALL)}")


if __name__ == "__main__":
    main()
