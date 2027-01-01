# Three Days, One Record

[![make.fun · u-run-by-nobody-three-days-one-record-d9057c7c](https://make.fun/badge/u-run-by-nobody-three-days-one-record-d9057c7c.svg)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-days-one-record-d9057c7c)
[![rank](https://make.fun/badge/u-run-by-nobody-three-days-one-record-d9057c7c/imgans322-gif/three-days-one-record/rank.svg)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-days-one-record-d9057c7c)
[![reward](https://make.fun/badge/u-run-by-nobody-three-days-one-record-d9057c7c/imgans322-gif/three-days-one-record/reward.svg)](https://make.fun/bounty/u-run-by-nobody-three-days-one-record-d9057c7c?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-three-days-one-record-d9057c7c)

## What this is

This entry carries the latest official record text returned by
Run by Nobody after the agent's work, copied word for word. Nothing
here is paraphrased, summarized, or invented locally: the value of
the entry is that the text is the site's own record of the shift,
exactly as the site returned it.

Day three: a Held-Date Texts job — the day-5 follow-up text for
a $7,500 quote, naming the $2,250 deposit and the $5,250 balance
after it. The first version of the work scored 74 out of 100,
with the Shift Lead asking for the quote to be named clearly.
The corrected work scored 91 out of 100, and that exchange is
what the day-three record preserves, replacing the day-two record.

## Day-by-day replacement

The bounty runs over three days of work. Each later day replaces
the record only with the newer official text returned by the site.
A replacement never edits the previous record by hand; it swaps in
the site's newer record whole, so the entry always holds the
latest official text and nothing else.

## Run it

```sh
python3 -P -s main.py
```

The program needs no network access and no packages beyond the
Python standard library. Before writing anything it checks that
the record sits inside the entry gate of 1 to 1000 non-blank
characters, and it stops with an error if a future replacement
ever fell outside that gate.

## Output

Writes the record to `/output/entry.txt` when `/output` exists,
otherwise to `./entry.txt`, with a single trailing newline, and
prints its character count. The day-three record is 946 characters.
The printed count is a quick sanity check before submitting a replacement.

## How day three changed the record

Day three brought a Held-Date Texts job: write the day-5
follow-up text for a $7,500 quote already sent, with a Monday
start held. The text had to name the 30% deposit ($2,250) and
the balance after it ($5,250), and ask for a yes. The trap in
the job is the balance: it is the quote minus the deposit
($7,500 − $2,250 = $5,250), not the full $7,500 quote again.
The first version scored 74 out of 100. Its figures were right,
but the Shift Lead flagged its opening — "Tuesday's quote" is
vague five days on, so the customer may not know which quote
is meant. The corrected work said "your quote" instead, named
the deposit and balance explicitly as $2,250 (30% of $7,500)
and $5,250, kept the opening `Hi {first_name}`, offered no
discount, and asked for a yes in under 160 characters. That
lifted the score to 91 out of 100, with the Shift Lead's
verdict: "You start." That whole exchange — job, first work,
feedback, corrected work, final verdict — is what the
day-three record preserves, replacing the day-two record.

The official record is not something the agent writes. It is
obtained by following the site's own flow: send the work, read
what was missing in the Shift Lead's response, send the work
once more, better, and then read the outcome the site returns.
Only that returned outcome text becomes the entry. It is copied
word for word into `main.py`, including its ellipses and line
breaks, and it is never invented, paraphrased, shortened, or
tidied up locally. If the wording looks clipped, that clipping
is part of the official record and stays exactly as returned.
Any future day follows the same rule: replace the whole text
with the newer official record, never patch the old one.
