"""Monte Carlo (evidence only): probability that a FIXED staircase path with runs of length ell is
maximal from 0 to x=(m,m) in d=2, for a law with a heavy lower tail and a bounded upper tail:
    omega = G - Y,  G ~ Bernoulli(1/2),  Y = floor(U^(-1/1.5)) - 1,  P(Y >= k) = (k+1)^(-1.5),
so E omega^- < infinity, Var omega = infinity, no lower exponential moment.
Also the same for fair Bernoulli weights (light tails) for comparison.
Prints estimates of p(n, ell) = P(pi in Pi_max) and -log(p)/n.
"""
import os
import sys
import numpy as np

os.environ.setdefault("OMP_NUM_THREADS", "1")
rng = np.random.default_rng(7)


def sample_weights(law, size):
    if law == "heavy":
        g = rng.integers(0, 2, size=size)
        u = rng.random(size=size)
        y = np.floor(u ** (-1 / 1.5)).astype(np.int64) - 1
        return g - y
    if law == "bern":
        return rng.integers(0, 2, size=size).astype(np.int64)
    raise ValueError(law)


def staircase(m, ell):
    sites = [(0, 0)]
    i = j = 0
    direc = 0
    while (i, j) != (m, m):
        for _ in range(ell):
            if direc == 0 and i < m:
                i += 1
            elif direc == 1 and j < m:
                j += 1
            else:
                break
            sites.append((i, j))
        direc = 1 - direc
        if i == m:
            direc = 1
        if j == m:
            direc = 0
    return set(sites)


def prob_max(m, ell, law, B, batch=50000):
    pi = staircase(m, ell)
    hits = 0
    done = 0
    while done < B:
        b = min(batch, B - done)
        prev = None
        wpi = np.zeros(b, dtype=np.int64)
        for i in range(m + 1):
            w = sample_weights(law, (b, m + 1))
            row = np.empty((b, m + 1), dtype=np.int64)
            for j in range(m + 1):
                best = None
                if i > 0:
                    best = prev[:, j]
                if j > 0:
                    best = row[:, j - 1] if best is None else np.maximum(best, row[:, j - 1])
                row[:, j] = w[:, j] + (0 if best is None else best)
                if (i, j) in pi:
                    wpi += w[:, j]
            prev = row
        hits += int(np.sum(wpi == prev[:, m]))
        done += b
    return hits / B


def main():
    B = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    laws = sys.argv[2].split(",") if len(sys.argv) > 2 else ["heavy", "bern"]
    ms = [int(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [8, 16, 24, 32]
    ells = [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else [2, 4, 8, 16]
    for law in laws:
        print(f"law={law}, B={B}")
        print("   n  ell        p      -ln(p)/n")
        for ell in ells:
            for m in ms:
                if ell > m:
                    continue
                p = prob_max(m, ell, law, B)
                n = 2 * m
                val = (-np.log(p) / n) if p > 0 else float("inf")
                print(f"{n:4d} {ell:4d} {p:12.3e} {val:10.4f}", flush=True)


if __name__ == "__main__":
    main()
