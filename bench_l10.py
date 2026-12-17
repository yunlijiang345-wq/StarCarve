"""Run with python -B bench_l10.py on Python 3.10+ (standard library).

Synthetic single-thread microbenchmark of L10's three scalar depth updates.
Only the slot counts and the B stock and cut parameters come from L10.
All input rows, the active index and zero-filled output buffers are prepared
outside timing. No AI, model I/O, geometry, guide construction, verification
or rendering is timed. Wall time is not an estimate of energy or total cost.
"""

import json
import platform
from itertools import permutations
from statistics import median
from time import perf_counter_ns


N = 161_748
K = 22_350
CAPS = (6.0, 4.35, 2.35)
EXTRA = (3.40, 1.00, 0.0)


def make_inputs():
    # A deterministic scatter, sorted in vertex order. No face data.
    active = sorted((104729 * j + 17) % N for j in range(K))
    if len(set(active)) != K:
        raise ValueError("The synthetic addresses must be distinct.")
    rows = [(0.0, 0.0, (0.0, 0.0, 0.0))] * N
    for j, i in enumerate(active):
        weight = (1 + (j * 53) % 997) / 997
        stock = 9.35 * weight * (0.70 + 0.30 * ((j * 31) % 251) / 250)
        goal = 8.0 * ((j * 79) % 991) / 990
        guides = tuple(weight * (goal + extra) for extra in EXTRA)
        rows[i] = (weight, stock, guides)
    return rows, active


def cut(row):
    weight, depth, guides = row
    for cap, guide in zip(CAPS, guides):
        depth -= min(cap * weight, max(0.0, depth - guide))
    return depth


def full(rows, active, out):
    for i in range(N):
        out[i] = cut(rows[i])


def masked(rows, active, out):
    for i in range(N):
        row = rows[i]
        if row[0] > 0.0:
            out[i] = cut(row)


def indexed(rows, active, out):
    for i in active:
        out[i] = cut(rows[i])


def main():
    rows, active = make_inputs()
    methods = (full, masked, indexed)
    samples = {fn.__name__: [] for fn in methods}
    expected = [0.0] * N
    full(rows, active, expected)
    if not all(0 <= v <= row[1] for v, row in zip(expected, rows)):
        raise ValueError("Depth is out of range.")
    if not any(0 < expected[i] < rows[i][1] for i in active):
        raise ValueError("The synthetic test must remove some stock.")

    # One warm-up per method. All six orders give each method two turns
    # in each position. Every timed run writes a fresh zeroed buffer.
    for run, order in enumerate((methods, *permutations(methods))):
        for fn in order:
            out = [0.0] * N
            start = perf_counter_ns()
            fn(rows, active, out)
            elapsed = perf_counter_ns() - start
            if out != expected:
                raise ValueError(f"{fn.__name__} produced different depths.")
            if run:
                samples[fn.__name__].append(elapsed / 1e6)

    med = {name: median(times) for name, times in samples.items()}
    print(json.dumps({
        "scope": "Synthetic scalar updates only, prebuilt indices, single thread",
        "excluded": "Setup, allocation, checks, AI, geometry, I/O, rendering",
        "python": platform.python_implementation() + " " + platform.python_version(),
        "slots_visited": {"full": N, "masked": N, "indexed": K},
        "three_pass_calls": {"full": N, "masked": K, "indexed": K},
        "all_depths_equal_every_run": True,
        "wall_ms_median": {k: round(v, 3) for k, v in med.items()},
        "wall_ms_samples": {k: [round(t, 3) for t in ts] for k, ts in samples.items()},
        "full_ms_div_indexed_ms": round(med["full"] / med["indexed"], 3),
        "masked_ms_div_indexed_ms": round(med["masked"] / med["indexed"], 3),
    }, indent=2))


if __name__ == "__main__":
    main()
