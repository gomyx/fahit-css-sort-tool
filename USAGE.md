# Using fahit-css-sort-tool

This usage guide shows how to run fahit-css-sort-tool on color values, from a one-off css sort check to a step in a CI job.

```sh
python -m fahit-css-sort-tool sample.color
```

From code:

```python
from main import run

code = run(["--write", "sample.color"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Flags

| Option | Effect |
|---|---|
| `-` | read from stdin |
| `--fail-fast` | stop at the first finding |
| `--limit N` | inspect at most N colors |
