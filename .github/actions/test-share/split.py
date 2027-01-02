"""The tests of one share, by the one rule every job that splits tests uses.

Reads the tests' names as the test programs list them, one to a line, and a
weights file of the tested repository, each line a test's seconds and its
name, and prints the names of the tests of share `share` of `shares`, one to
a line. Tests go longest first, a test with no weight counting as the median
weight and, with no weights at all, as one second, ties by name, each to the
share whose total is least so far, ties to the lowest share. The tests the
file does not name are printed, so a new heavy test is seen to need weighing. So a split
depends only on the names and the committed file, never on an earlier run.
"""

import statistics
import sys


def main() -> None:
    listed, weights, share, shares = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    with open(listed, encoding="utf-8") as f:
        names = sorted({line.rstrip("\n") for line in f if line.strip()})
    known: dict[str, float] = {}
    try:
        with open(weights, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if not line.strip() or line.startswith("#"):
                    continue
                seconds, name = line.split(" ", 1)
                known[name] = float(seconds)
    except FileNotFoundError:
        pass
    default = statistics.median(known.values()) if known else 1.0
    weight = {name: known.get(name, default) for name in names}
    unweighed = [name for name in names if name not in known]
    if unweighed:
        print(
            f"{len(unweighed)} tests the weights file does not name, each counted "
            f"as the median of {default:.1f} seconds, to weigh again",
            file=sys.stderr,
        )
        for name in unweighed:
            print(f"  {name}", file=sys.stderr)
    totals = [0.0] * shares
    mine = []
    for name in sorted(names, key=lambda n: (-weight[n], n)):
        least = min(range(shares), key=lambda i: (totals[i], i))
        totals[least] += weight[name]
        if least == share - 1:
            mine.append(name)
    print(
        f"share {share} of {shares}, {len(mine)} of {len(names)} tests, "
        f"{totals[share - 1]:.0f} of {sum(totals):.0f} weighted seconds",
        file=sys.stderr,
    )
    for name in sorted(mine):
        print(name)


if __name__ == "__main__":
    main()
