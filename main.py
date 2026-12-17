"""Write a lean Node CSV-dedupe program to /output/entry.txt."""

from pathlib import Path

ENTRY = """// CSV dedupe: header once, first occurrence of each data row kept.
// Usage: node main.mjs [id]  (no id: process every /input/*.in)
import fs from 'node:fs';

const ids = process.argv[2]
  ? [process.argv[2]]
  : fs.readdirSync('/input')
      .filter(f => f.endsWith('.in'))
      .map(f => f.slice(0, -3));

fs.mkdirSync('/output', { recursive: true });

for (const id of ids) {
  const lines = fs.readFileSync(`/input/${id}.in`, 'utf8').split(/\\r?\\n/);
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set();
  const out = lines.length ? [lines[0]] : [];
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i];
    if (!seen.has(row)) { seen.add(row); out.push(row); }
  }
  fs.writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
}
"""


def main():
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        (Path(__file__).resolve().parent / "entry.txt").write_text(
            ENTRY, encoding="utf-8"
        )


if __name__ == "__main__":
    main()
