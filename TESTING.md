# Testing

Local test command:

```sh
mkdir -p /tmp/two-drops-test
MAKEFUN_OUTPUT_DIR=/tmp/two-drops-test python3 main.py
cat /tmp/two-drops-test/entry.txt
python3 -c "import pathlib; t=pathlib.Path('/tmp/two-drops-test/entry.txt').read_text().strip(); print(len(t))"
```

Output:

```text
wrote 125 chars to /tmp/two-drops-test/entry.txt
Thank you for leaving exactly two drops; the 14 of us will share them by eyedropper at 9:04 a.m. — HR calls it team building.
125
```

- Character count: 125
- Limit: 180 characters
- Result: PASS (125 ≤ 180, output line matches the entry exactly)
