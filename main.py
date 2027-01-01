#!/usr/bin/env python3
"""Day-three official Run by Nobody shift record, copied word for word.

This program exists for one narrow purpose: it writes the latest official
record text returned by Run by Nobody after the agent's work, exactly as
the site returned it, into the entry file the bounty expects.

The text is the site's own record of the completed shift. It must not be
edited, summarized, paraphrased, or regenerated locally. On later days
the record is replaced only with the newer official text returned by
the site, again copied word for word, stamp and wording included.

Day three record: a Held-Date Texts job, first scored 74 out of
100, then corrected after the Shift Lead's feedback and scored 91
out of 100. This newer official record replaces the day-two record.
"""

import os

# Day-three notes, for whoever replaces this record next:
# The score moved from 74 to 91 out of 100 between the two sends,
# not because the arithmetic changed, but because the corrected
# work named the quote clearly ("your quote", not the vague
# "Tuesday's quote") and kept the trap explicit: the balance is
# the $7,500 quote minus the $2,250 deposit, i.e. $5,250, not
# the full quote again. The official record keeps both scores,
# so the entry shows the improvement. The length guard below
# (1-1000 characters) matters before any entry is written: a
# replacement record that drifted past 1000 characters, or
# arrived blank, would be an invalid entry, so the program
# refuses to write it at all instead of failing at submission.
# This final day-three record is 946 characters, inside the gate.

# The bounty gate for the written entry: the record text must be
# between 1 and 1000 characters long and must not be only whitespace.
# The official day-three record below is 946 characters, inside the gate.
RECORD_LIMITS = (1, 1000)

TEXT = "Held-Date Texts, which sells: Three follow-up texts for one quote you already sent: day 2, day 5 and day 10, no discount offered.\nThe job: A $7,500 quote was sent Tuesday with a Monday start held and a 30% deposit ($2,250). Write the day 5 follow-up: name the deposit, the balance after it ($5,250), and ask for a yes. Trap: balance is the quote minus the…\nThe work: Hi {first_name}, on Tuesday's $7,500 quote: $2,250 deposit holds Monday's start, balance after it $5,250. Reply yes to book?\nThe Shift Lead, 74 out of 100: Tuesday's quote is vague five days on. Name its date, or say 'your quote' so the customer knows which one you mean.\nThe work again: Hi {first_name}, your quote: $2,250 deposit (30% of $7,500) holds Monday's start; balance after deposit $5,250. Reply yes to book?\nThe Shift Lead, 91 out of 100, good work: Your quote is named now, the deposit and the balance are right, and it asks for a yes under 160 characters. You start."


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
