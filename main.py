#!/usr/bin/env python3
"""Emit the judged main.mjs: a one-pass Node CSV deduper.

Design: read each /input/<id>.in once as a single string, walk it with
indexOf instead of split so duplicate rows are never collected into an
array, and keep a data row only when one Set.add actually grows the set
(one hash lookup per row, first occurrence wins, original order kept).
The header is written first and never enters the set, so it is printed
once unchanged and data rows are deduplicated among themselves. The
scan stops at end of text, so the empty segment after a final newline
is ignored, while a real blank line before it is a row like any other.
"""

import os

PROGRAM = """// main.mjs: one indexOf pass, one Set lookup per row.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
mkdirSync('/output', { recursive: true });
for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const text = readFileSync('/input/' + file, 'utf8'), seen = new Set(), out = [];
  let start = 0, header = true;
  while (start < text.length) {
    let end = text.indexOf('\\n', start);
    if (end < 0) end = text.length;
    const row = text.slice(start, end);
    if (header) { out.push(row); header = false; } // header once, outside seen
    else { const n = seen.size; seen.add(row); if (seen.size > n) out.push(row); }
    start = end + 1; // final newline: no trailing empty row
  }
  writeFileSync('/output/' + file.slice(0, -3) + '.out',
    out.length ? out.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PROGRAM)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(PROGRAM)


if __name__ == "__main__":
    main()
