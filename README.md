# fahit-css-sort-tool

fahit-css-sort-tool is a Python utility that inspects color values for css sort issues and returns a precise exit code.

fahit-css-sort-tool - css sort for color values, in Python


## Documentation

- [Usage guide](./USAGE.md): commands, flags and exit codes
- [Design notes](./DESIGN.md): scope and the decisions behind the output format
- [FAQ](./FAQ.md): common questions about css sort
- [Changelog](./CHANGELOG.md): what changed in each release
- [Examples](./EXAMPLES.md): sample inputs and the reports they produce
- [Releases](https://github.com/gomyx/fahit-css-sort-tool/releases) and [wiki](https://github.com/gomyx/fahit-css-sort-tool/wiki)

## Getting it

```sh
pip install git+https://github.com/gomyx/fahit-css-sort-tool
```

Single file, standard library only. Works on Python 3.10 or newer.

## Running it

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

## Motivation

The short version: sRGB values are gamma-encoded, so averaging them darkens the result. Also, WCAG contrast uses relative luminance, not perceived lightness.

## What it catches

- Hex colors come in 3, 4, 6 and 8 digit forms.
- HSL lightness is not perceptually uniform; OKLCH is closer.
- Alpha may be written as 0-1 or as a percentage.

## Questions

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.

**How big can inputs be?**
Inputs are processed color by color, so size is bounded by disk, not memory.

**Will it modify my color values?**
No. `--write` creates a separate file and leaves the original alone.


## Helping out

Patches with a fixture are easy to merge.

## Notes on color values

SRGB values are gamma-encoded, so averaging them darkens the result. WCAG contrast uses relative luminance, not perceived lightness. Hex colors come in 3, 4, 6 and 8 digit forms. HSL lightness is not perceptually uniform; OKLCH is closer. Alpha may be written as 0-1 or as a percentage. Named CSS colors differ slightly from X11 names with the same spelling.

## Sample output

```
fahit-css-sort-tool [note] color #1: sRGB values are gamma-encoded, so averaging them darkens the
fahit-css-sort-tool [note] color #2: WCAG contrast uses relative luminance, not perceived lightne
fahit-css-sort-tool [pass] color #3: hex colors come in 3, 4, 6 and 8 digit forms
fahit-css-sort-tool [repair] color #4: HSL lightness is not perceptually uniform; OKLCH is closer
fahit-css-sort-tool [pass] color #5: alpha may be written as 0-1 or as a percentage
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Findings go to stdout, diagnostics to stderr. Strict by default, with flags to loosen. Output is ordered and reproducible.

## History

- v0.1.0: initial tagged release.
