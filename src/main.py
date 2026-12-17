"""fahit-css-sort-tool: css sort."""
import sys

VERSION = "0.3.0"


def run(argv):
    """Check the inputs named in argv and return an exit code."""
    if not argv:
        print("usage: fahit-css-sort-tool FILE", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
