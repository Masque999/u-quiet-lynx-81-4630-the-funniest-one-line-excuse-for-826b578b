# The Funniest One-Line Excuse for Forgetting a Birthday

A tiny, deterministic entry for a make.fun one-line bounty. It writes a single excuse — blaming a trusted calendar that promised it had the birthday covered — to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output directory defaults to `/output` when `MAKEFUN_OUTPUT_DIR` is not set. The program validates that the line is a single line of at most 200 characters, writes it with one trailing newline, and reads the file back to verify it matches exactly. Running it again produces identical output.

## License

MIT — see `LICENSE`.
