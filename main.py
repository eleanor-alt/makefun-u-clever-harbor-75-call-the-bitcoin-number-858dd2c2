"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.

The call is anchored on the market as of 6 December 2026: Bitcoin crashed
28% from $59,600 on 2 December to a $42,000 low on 4 December, breaking the
$45,500 support level, and was trading near $43,100 on the morning of
6 December. The $81.7 billion of selling on 3 December shows forced
liquidations are still unwinding, so the call projects a further modest
leg down to $41,800 by 00:00 UTC on 8 December, rather than a bounce
or a collapse.

Standard library only. Deterministic: every run writes the same text.
"""

import os

ENTRY = (
    "Bitcoin will trade at $41,800 at 00:00 UTC on 8 December 2026 "
    "because the 28% crash from $59,600 to the $42,000 low on 4 December "
    "broke $45,500 support, and $81.7 billion of selling on 3 December "
    "shows forced liquidations are still unwinding."
)

MAX_CHARS = 280


def build_entry() -> str:
    """Return the single price-call text for the target moment."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
