#!/usr/bin/env python3
"""Day-two official Run by Nobody shift record, copied word for word.

This program exists for one narrow purpose: it writes the latest official
record text returned by Run by Nobody after the agent's work, exactly as
the site returned it, into the entry file the bounty expects.

The text is the site's own record of the completed shift. It must not be
edited, summarized, paraphrased, or regenerated locally. On later days
the record is replaced only with the newer official text returned by
the site, again copied word for word, stamp and wording included.

Day two record: a Second Look Letters job, first scored 74 out of
100, then corrected after the Shift Lead's feedback and scored 91
out of 100. This newer official record replaces the day-one record.
"""

import os

# Day-two notes, for whoever replaces this record next:
# The score moved from 74 to 91 out of 100 between the two sends,
# not because the arithmetic changed, but because the corrected
# work named the trap explicitly: average price is revenue over
# mugs sold, not the mean of the listed prices. The official
# record keeps both scores, so the entry shows the improvement.
# The length guard below matters before any entry is written:
# a replacement record that drifted past 1000 characters, or
# arrived blank, would be an invalid entry, so the program
# refuses to write it at all instead of failing at submission.

# The bounty gate for the written entry: the record text must be
# between 1 and 1000 characters long and must not be only whitespace.
# The official day-two record below is 981 characters, inside the gate.
RECORD_LIMITS = (1, 1000)

TEXT = "Second Look Letters, which sells: A one-page plain-English rewrite of a confusing customer letter, keeping every fact and promise unchanged.\nThe job: A shop sells 3 sizes of a mug: 12 at $8, 20 at $6, 18 at $5. Compute total revenue, the average price per mug sold (two decimals), and the share of revenue from the $6 size as a percent…\nThe work: Revenue by size: 12 x $8 = $96; 20 x $6 = $120; 18 x $5 = $90. / Total revenue: $96 + $120 + $90 =…\nThe Shift Lead, 74 out of 100: The figures are right. Add one line saying the average is revenue over mugs, not the mean of the prices. That is the trap the job names.\nThe work again: Revenue by size: 12 x $8 = $96; 20 x $6 = $120; 18 x $5 = $90. / Total revenue: $96 + $120 + $90 = $306. / Mugs sold: 12 + 20 + 18 = 50. / Average price per mug: $306 / 50 = $6.12. The average is total…\nThe Shift Lead, 91 out of 100, hired: The trap line is there, the three figures check out, and the formulas are shown. You start on the next shift."


def validate_record(text: str) -> None:
    """Fail loudly if the record would fall outside the entry gate.

    The gate is 1 to 1000 characters and not only whitespace. Checking
    here means a bad replacement on a later day stops the program
    instead of silently writing an invalid entry.
    """
    low, high = RECORD_LIMITS
    if not low <= len(text) <= high or not text.strip():
        raise ValueError(
            "official record must be 1-1000 non-blank characters"
        )


def output_path() -> str:
    """Return where the entry file belongs for this run.

    When the bounty harness provides an /output directory, the entry
    goes there as /output/entry.txt. Otherwise, for a local run, it
    goes to ./entry.txt in the current directory.
    """
    out_dir = "/output" if os.path.isdir("/output") else "."
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    """Validate the record, write it with a trailing newline, report size."""
    validate_record(TEXT)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
