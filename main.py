"""Write the judged Node.js program to the output directory."""

import os

# The entry text: a self-contained Node.js 22 program, stdlib only.
ENTRY = """const fs = require("fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
// Keep the first record seen for each id; drop later duplicates.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}
// Compare with < and > so large safe-integer ids sort numerically.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);
process.stdout.write(JSON.stringify(survivors));
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
