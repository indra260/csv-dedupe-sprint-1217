import os

PROGRAM = """// main.mjs - one-pass CSV dedupe; header peeled, printed unchanged.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from 'node:fs';
mkdirSync('/output', { recursive: true });
for (const f of readdirSync('/input')) {
  if (!f.endsWith('.in')) continue;
  let s = readFileSync('/input/' + f, 'utf8');
  const t = '/output/' + f.slice(0, -3) + '.out';
  if (!s) { writeFileSync(t, ''); continue; }
  // Rows keep their \\n: one slice is key and output line alike;
  // a trailing empty line never becomes a row.
  if (!s.endsWith('\\n')) s += '\\n';
  const h = s.indexOf('\\n') + 1, seen = new Set();
  let out = s.slice(0, h), n = 0;
  for (let i = h, j; i < s.length; i = j + 1) {
    j = s.indexOf('\\n', i);
    const row = s.slice(i, j + 1);
    seen.add(row); // size grows only on a first occurrence
    if (seen.size > n) { n = seen.size; out += row; }
  }
  writeFileSync(t, out);
}
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(PROGRAM)
