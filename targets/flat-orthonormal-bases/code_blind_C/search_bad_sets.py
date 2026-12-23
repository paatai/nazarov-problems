"""Hill climbing for bad frequency sets, J = (-1,2), real Xi, N small (illustration, not part of the proof).

Two quantities are maximized over Xi (random starts, then random local changes):
  R(Xi) = (1/N) int_I (|K(x,a)|^2 + |K(x,b)|^2) dx                       Lemma 1.2(b) gives R <= 1
  E(Xi) = average over s in {0.11, 0.5, 0.89} of (1/N) sum_j sup_J d |v_j(s)|^2    Theorem U: bounded by a constant
Usage: python3 search_bad_sets.py [seconds per pair (N, quantity)]
"""
import sys
import time
import numpy as np
from check_theorem_U import Grid, onb, a, b

G = Grid(300)
X, W = G.x, G.w
DIST = np.minimum(X - a, b - X)
IN = (X >= 0) & (X <= 1)
ENDS = G.evaluate([a, b])


def data(xi):
    z = np.sort(np.asarray(xi, float)).astype(complex)
    z -= (z.real.max() + z.real.min()) / 2
    Q = onb(G, z)
    qa, qb = ENDS @ Q
    return z, Q, qa, qb


def R(xi):
    z, Q, qa, qb = data(xi)
    return (W[IN] * (abs(Q[IN] @ qa.conj()) ** 2 + abs(Q[IN] @ qb.conj()) ** 2)).sum() / len(z)


def E(xi):
    z, Q, qa, qb = data(xi)
    N = len(z)
    D = np.diag(z)
    for k in range(N):
        D[:k, k] = -1j * (qb[k] * np.conj(qb[:k]) - qa[k] * np.conj(qa[:k]))
    H0 = (D + D.conj().T) / 2
    B = np.outer(qa.conj(), qa) + np.outer(qb.conj(), qb)
    out = 0
    for s in (0.11, 0.5, 0.89):
        V = Q @ np.linalg.eigh(H0 + s * B)[1]
        out += (DIST[:, None] * abs(V) ** 2).max(0).mean() / 3
    return out


def climb(f, N, seconds, rng):
    t0, best = time.time(), (0, None)
    while time.time() - t0 < seconds:
        kind = rng.integers(3)
        if kind == 0:
            xi = np.arange(N) * rng.uniform(0.2, 8)
        elif kind == 1:
            xi = rng.uniform(0, rng.choice([2, 10, 30, 80]), N)
        else:
            c = rng.uniform(0, 80, max(1, N // 3))
            xi = rng.choice(c, N) + rng.normal(0, rng.choice([1e-3, 0.3, 2]), N)
        val, step, fail = f(xi), 2.0, 0
        while step > 0.01 and time.time() - t0 < seconds:
            y = xi.copy()
            k = rng.integers(1, N + 1)
            idx = rng.choice(N, k, replace=False)
            y[idx] += rng.normal(0, step, k)
            y -= y.min()
            if y.max() > 120:
                continue
            v = f(y)
            if v > val:
                xi, val, fail = y, v, 0
            else:
                fail += 1
                if fail > 40:
                    step, fail = step / 2, 0
        if val > best[0]:
            best = (val, np.sort(xi - xi.min()))
    return best


if __name__ == "__main__":
    sec = float(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = np.random.default_rng(11)
    for name, f in (("R", R), ("E", E)):
        for N in (2, 4, 8, 14):
            v, xi = climb(f, N, sec, rng)
            print(f"{name} N={N:2d}: largest value found {v:.3f} at {np.round(xi, 2).tolist()}", flush=True)
