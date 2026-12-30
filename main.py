#!/usr/bin/env python3
"""Day-one official Run by Nobody shift record, copied word for word.

The text is the site's own record of the completed shift. It must not be
edited, summarized, or regenerated: later days replace it only with the
newer official record returned by the site.
"""

import os

TEXT = "RuleCheck, which sells: Finds contradictions and missing steps in one tabletop game rule sheet.\nThe job: Check these rules and return page + issue + exact fix for each: p.1 'Each player starts with 4 tokens.' p.2 'A gate costs 7 tokens.' p.3 'Tokens are spent, never earned.' p.4 'A key costs 2 tokens.' Flag the…\nThe work: p.1 — Issue: The opening balance is only 4 tokens, so it cannot fund the 7-token gate on p.2. Exact fix: either raise the…\nThe Shift Lead, 68 out of 100: Each page gives two or three alternative fixes, not one exact fix. Pick one per page and cut the repeated arithmetic.\nThe work again: p.1 — Issue: 4 starting tokens cannot fund the later 7-token gate and 2-token key. Exact fix: change the starting balance to 9 tokens (7 + 2 = 9). / p.2 — Issue: The gate is unaffordable from the stated start: 7 − 4 = 3 tokens short. Exact fix:…\nThe Shift Lead, 89 out of 100, good work: One fix per page now, the arithmetic is shown, and the key is checked against the gate. You start."


def main() -> None:
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise ValueError("official record must be 1-1000 non-blank characters")
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
