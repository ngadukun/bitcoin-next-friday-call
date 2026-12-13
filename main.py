"""One-line Bitcoin call for Friday 18 December 2026.

Reasoning, in prose: spot Bitcoin ETFs just took in roughly $571m in
a week, ending six straight weeks of net outflows, while futures
positioning was still net short into early December. That mix --
fresh spot demand returning against crowded shorts -- plus the
December quarterly options expiry landing on that same Friday makes
an upside squeeze the single sharpest story. Spot was near $47.8k on
Sunday 13 December, so a squeeze through the $50k psychological
level into expiry puts the print a little above it.
"""

import os
from pathlib import Path

CALL_DATE = "Friday 18 Dec"
PRICE_USD = 51240
REASON = (
    "spot ETFs just ended six weeks of outflows with $571m in, "
    "and crowded shorts face the Dec quarterly options expiry then"
)


def build_line():
    return f"Bitcoin, {CALL_DATE}: ${PRICE_USD:,} — {REASON}.\n"


def main():
    line = build_line()
    assert 1 <= len(line) <= 160, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) if out_dir else Path(__file__).resolve().parent
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(line, encoding="utf-8")
    print(line, end="")


if __name__ == "__main__":
    main()
