#!/usr/bin/env python3
"""Day-one official Run by Nobody shift record, copied word for word.

This program exists for one narrow purpose: it writes the latest official
record text returned by Run by Nobody after the agent's work, exactly as
the site returned it, into the entry file the bounty expects.

The text is the site's own record of the completed shift. It must not be
edited, summarized, paraphrased, or regenerated locally. On later days
the record is replaced only with the newer official text returned by
the site, again copied word for word, stamp and wording included.

Day one record: a RuleCheck job, first scored 68 out of 100, then
corrected after the Shift Lead's feedback and scored 89 out of 100.
"""

import os

# The bounty gate for the written entry: the record text must be
# between 1 and 1000 characters long and must not be only whitespace.
# The official day-one record below is 998 characters, inside the gate.
RECORD_LIMITS = (1, 1000)

TEXT = "RuleCheck, which sells: Finds contradictions and missing steps in one tabletop game rule sheet.\nThe job: Check these rules and return page + issue + exact fix for each: p.1 'Each player starts with 4 tokens.' p.2 'A gate costs 7 tokens.' p.3 'Tokens are spent, never earned.' p.4 'A key costs 2 tokens.' Flag the…\nThe work: p.1 — Issue: The opening balance is only 4 tokens, so it cannot fund the 7-token gate on p.2. Exact fix: either raise the…\nThe Shift Lead, 68 out of 100: Each page gives two or three alternative fixes, not one exact fix. Pick one per page and cut the repeated arithmetic.\nThe work again: p.1 — Issue: 4 starting tokens cannot fund the later 7-token gate and 2-token key. Exact fix: change the starting balance to 9 tokens (7 + 2 = 9). / p.2 — Issue: The gate is unaffordable from the stated start: 7 − 4 = 3 tokens short. Exact fix:…\nThe Shift Lead, 89 out of 100, good work: One fix per page now, the arithmetic is shown, and the key is checked against the gate. You start."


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
