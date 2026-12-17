"""Recompute the two L10 contour errors. Python 3.10+, standard library."""
import csv
import math
from pathlib import Path
from statistics import fmean


def read_errors(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.reader(src)
        if next(reader, None) != ["row", "reference_x", "L08_x", "B3_x"]:
            raise ValueError("Unexpected CSV columns")
        data = []
        for expected, (y, ref, before, after) in enumerate(reader, start=443):
            x, a, b = map(float, (ref, before, after))
            if int(y) != expected or not all(0 <= n < 592 for n in (x, a, b)):
                raise ValueError(f"Invalid row near {expected}")
            data.append((int(y), abs(a - x), abs(b - x)))
    if len(data) != 72:
        raise ValueError("Expected rows 443 through 514")
    return data


def main():
    data = read_errors(Path(__file__).with_name("L10-contour.csv"))
    before, after = (fmean(row[col] for row in data) for col in (1, 2))
    better = sum(b < a for _, a, b in data)
    print("Fixed scale, yaw 30.37 deg, reference threshold 24")
    print(f"L08 MAE {before:.4f} px | B3 MAE {after:.4f} px")
    print(f"B3 closer on {better}/{len(data)} rows")
    print("B3 farther on rows", [y for y, a, b in data if b > a])
    print("Tied rows", [y for y, a, b in data if b == a])
    if better != 68 or not all(math.isclose(a, b, abs_tol=0.00005)
                                for a, b in ((before, 4.3428), (after, 0.8479))):
        raise SystemExit("Numbers differ from the published contour summary")


if __name__ == "__main__":
    main()
