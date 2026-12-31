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

Day two: a Second Look Letters job. The first version of the work
scored 74 out of 100, with the Shift Lead asking for one line
naming how the average is calculated. The corrected work scored
91 out of 100, and that exchange is what the day-two record
preserves, replacing the day-one record.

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
prints its character count. The day-two record is 981 characters.
The printed count is a quick sanity check before submitting a replacement.
