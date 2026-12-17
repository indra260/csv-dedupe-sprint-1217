# One-Pass indexOf CSV Dedupe — one Set lookup per row, header preserved

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![Reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/indra260/csv-dedupe-sprint-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

## About

Bounty: https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

@naakent's entry for "Fastest CSV Dedupe Sprint in Node" on make.fun.
The judged text is a complete `main.mjs` that reads every
`/input/<id>.in` once as a single string and walks it with `indexOf`
instead of `split`, so no array of duplicate rows is ever built. The
header is pushed first and never enters the set, so it is printed once
unchanged; each data row is kept only when a single `Set.add` actually
grows the set — one hash lookup per row, first occurrence wins,
original order kept, rows compared as whole lines. The scan stops at
end of text, so the empty segment after a final newline is ignored
while a real blank line before it stays a row, and the output is one
`join` with a newline ending every line. `main.py` in this repo emits
that program to `/output/entry.txt`, deterministically, standard
library only, inside the 1,000-character gate.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT, as declared in the LICENSE file.
