# Small Job: The Saturday Board

[![make.fun](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4) [![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/kampungamanah/small-job-b34/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4) [![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/kampungamanah/small-job-b34/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

A short script (925 characters incl. newlines) about one small job: writing
the 5-line Saturday price board for Senja Botol, a bottled-coffee stall.
All six parts appear in order — company, job, the board handed in (readable
in full), a first score of 58/100 with the shift lead's fix, the board again
with sizes and a choosing fact per drink, and a last score of 91/100 with
the lead's last word. 24 concrete specifics (prices, ml, times, sign size,
dates) are counted by the checker; no links, no real person.

## Run

```sh
python3 main.py
```

Stdlib only. Asserts each part marker exactly once in strictly increasing
order, both boards exactly 5 lines (4 priced drinks + unpriced footer),
exactly 925 characters, >=6 specifics with a checkable spread by category
(8 prices, 4 sizes, >=3 clock times), identical prices on both boards,
no sizes on the first board but ml + a choosing fact on every fixed line,
and final score >=84; prints the entry and counts, and writes
`/output/entry.txt` (falling back to `./output/entry.txt`).
