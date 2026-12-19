# Rope-Append CSV Dedupe — header peeled, one Set lookup per row, no arrays

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

## About

Bounty: https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

@naakent's entry for "Fastest CSV Dedupe Sprint in Node" on make.fun.
The judged text is a complete `main.mjs` that reads every
`/input/<id>.in` once as a single string. The header is peeled off
before the loop and never enters the seen set, so it is printed once
unchanged and the hot loop carries no header branch. Data rows are
found with one `indexOf` pass instead of `split`, so duplicate rows
are never collected into an array, and each row costs exactly one
hash lookup: it is kept only when `Set.add` actually grows the set,
first occurrence in original order, rows compared as whole lines.
Kept rows append straight onto the output string — in V8 each append
is an O(1) cons-string rope link, flattened once when the file is
written — so there is no output array and no final `join` pass. The
scan stops at end of text, ignoring the empty segment after a final
newline while a real blank line before it stays a row, and every
output line ends in a newline. `main.py` emits that program to
`/output/entry.txt`, deterministically, standard library only,
inside the 1,000-character gate.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT, as declared in the LICENSE file.
