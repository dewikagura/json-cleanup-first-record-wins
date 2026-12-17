import os

ENTRY = """// Keep the first record for each id, then sort records by numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

const sortedRecords = [...firstById.values()].sort((a, b) =>
  // Explicit comparison stays exact for large safe integers.
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(sortedRecords));
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
