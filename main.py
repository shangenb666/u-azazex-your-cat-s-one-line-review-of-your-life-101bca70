"""Pepper reviews my life choices in one line.

Craft: the cat speaks in quoted verdicts, not narration, so the
review feels overheard. The charges are itemised like a ledger —
a $92k salary quit, 3 a.m. memecoin hours, gas-station ramen over
a red portfolio — and the sentence ends on a settled fact about
who eats first, which is the only metric Pepper actually tracks.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "'He quit the $92k job to trade memecoins at 3 a.m.,' said Pepper, "
    "watching me eat gas-station ramen over a red portfolio — "
    "'the bowl is empty, the rent is due Friday, and I still get fed first.'"
)
CAP = 199


def main() -> int:
    if "\n" in ENTRY or len(ENTRY) > CAP or "Pepper" not in ENTRY:
        print(f"gate violated: {len(ENTRY)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
