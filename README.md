# JSON Cleanup: Keep the First Record for Each ID, Sorted Numerically

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/dewikagura/json-cleanup-first-record-wins/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/dewikagura/json-cleanup-first-record-wins/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A single Node.js (stdlib-only) program that cleans a JSON array of records:
it keeps the first record for each `id`, drops later duplicates, and prints
the survivors sorted by ascending numeric `id` — negatives and large safe
integers included — with every field preserved untouched. An empty array
prints `[]`.

## How it works

- Reads all of stdin and parses it as a JSON array of objects.
- One pass with a `Map` keyed by `id`: a record is stored only if its `id`
  has not been seen, so the first record wins and later duplicates are
  dropped without any quadratic rescans.
- Sorts the kept records with an explicit `<` / `>` comparator instead of
  subtraction, which stays exact for large safe integers and orders
  negatives numerically (never as strings).
- Writes exactly one JSON array to stdout — no logging, no extra output.

## Running

`main.py` writes the program text to `/output/entry.txt`:

```sh
python3 main.py
```

The entry program itself runs under Node 22+:

```sh
echo '[{"id":2,"name":"first"},{"id":1},{"id":2,"name":"dropped"}]' | node entry.js
# [{"id":1},{"id":2,"name":"first"}]
```

## License

MIT — see [LICENSE](LICENSE).
