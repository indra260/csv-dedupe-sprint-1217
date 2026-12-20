# One-Pass Rope CSV Dedupe (901 chars)

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A judged-text entry for the Fastest CSV Dedupe Sprint in Node: `main.py`
writes the Node program `main.mjs` (901 chars) to `/output/entry.txt`.

The program peels the header off first and prints it unchanged, then makes
one `indexOf` pass over the remaining rows. Every row slice keeps its
trailing newline, so a single slice serves as both the exact whole-line
`Set` key and the output line — no split array, no per-row concatenation.
One `Set.add` per row does the lookup: the set size grows only on a first
occurrence, and only then is the row rope-appended to the output. A single
trailing empty line never becomes a row, an empty input yields an empty
output, and non-`.in` files are skipped.

Verified locally: fuzzed against a naive split-based oracle (622 cases,
0 mismatches) and benchmarked against that naive baseline on five large
patterns (unique, 50% duplicates, 90% duplicates, adjacent duplicates,
long rows), winning all five.
