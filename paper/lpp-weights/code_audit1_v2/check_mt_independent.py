"""Independent check (audit 1, version 2) of code/lower_tail.py: C = number of maximal paths and MT = minimal
number of turns of a maximal path from 0 to x = (a, b), d = 2.

The reference is written from the definitions, not from lower_tail.py: all monotone lattice paths of the box are
enumerated recursively, the weights are summed with Python integers (no overflow possible), and the turns are the
interior indices k with a change of step direction.  Boxes have sides up to 8 (up to 12870 paths), and the weights are
drawn from the laws of the paper, including the heavy lower tails with values of order -2^48.  A second test plants
very negative weights on whole rows or columns to force maximal paths with few turns.
"""
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, "/workspace/paper/lpp-weights/code")
import lower_tail as lt  # noqa: E402


def all_paths(a, b):
    out = []

    def rec(i, j, steps):
        if i == a and j == b:
            out.append(tuple(steps))
            return
        if i < a:
            steps.append(1)
            rec(i + 1, j, steps)
            steps.pop()
        if j < b:
            steps.append(2)
            rec(i, j + 1, steps)
            steps.pop()

    rec(0, 0, [])
    return out


def reference(w, paths):
    best, cnt, mt = None, 0, None
    for steps in paths:
        i = j = 0
        tot = int(w[0, 0])
        for s in steps:
            if s == 1:
                i += 1
            else:
                j += 1
            tot += int(w[i, j])
        turns = sum(1 for k in range(1, len(steps)) if steps[k] != steps[k - 1])
        if best is None or tot > best:
            best, cnt, mt = tot, 1, turns
        elif tot == best:
            cnt += 1
            mt = min(mt, turns)
    return cnt, mt


def dp(w):
    a, b = w.shape[0] - 1, w.shape[1] - 1
    C, MT = lt.turns_from_weights(lambda s, idx: w[idx, s - idx][None, :], a, b, 1)
    return int(round(C[0])), int(MT[0])


def main():
    rng = np.random.default_rng(20261208)
    cache = {}
    bad = total = 0
    for law in ["heavy15", "heavy11", "bern"]:
        for _ in range(120):
            a, b = int(rng.integers(1, 9)), int(rng.integers(1, 9))
            paths = cache.setdefault((a, b), all_paths(a, b))
            w = lt.sample(law, rng, (a + 1, b + 1))
            total += 1
            if dp(w) != reference(w, paths):
                bad += 1
        print(f"random  law={law:8s} boxes=120 sides 1..8  mismatches so far={bad}", flush=True)
    planted = 0
    for _ in range(150):
        a, b = int(rng.integers(2, 9)), int(rng.integers(2, 9))
        paths = cache.setdefault((a, b), all_paths(a, b))
        w = lt.sample("bern", rng, (a + 1, b + 1))
        r = int(rng.integers(0, b + 1))
        mask = np.ones_like(w, dtype=bool)
        mask[:, r] = False
        w[mask & (rng.random(w.shape) < 0.7)] -= 1 << 47
        total += 1
        planted += 1
        if dp(w) != reference(w, paths):
            bad += 1
    print(f"planted boxes (very negative weights off one column) = {planted}, mismatches so far={bad}", flush=True)
    print(f"total boxes = {total}, mismatches (C or MT) = {bad}", flush=True)


if __name__ == "__main__":
    main()
