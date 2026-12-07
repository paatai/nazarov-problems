"""Three lattice clusters (centres 0, w, 2w): the smallest open case of Lemma M.  Evidence only.

Starts include 'comb' sets adapted to the fast period 2*pi/w (relative density 1/4 or 1/2 near the end of I).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
from search import basis, solve_fixed_E, ratio_for, cheb_value


def ncomp(E):
    return int(np.sum(np.diff(E.astype(int)) == 1) + E[0])


def starts(t, x, w, rng):
    N = len(t)
    out = [("end", t > 1 - x)]
    for dens in (0.25, 0.5):
        frac = (w * t / (2 * np.pi)) % 1.0
        out.append((f"comb{dens}", (t > 1 - x / dens) & (frac < dens)))
    E = np.zeros(N, bool)
    for cpos in rng.random(8):
        E |= np.abs(t - cpos) < x / 16
    out.append(("rand", E))
    return out


def run(centres, mults, x, N=4000, iters=20, seed=0):
    rng = np.random.default_rng(seed)
    t = (np.arange(N) + 0.5) / N
    Phi = basis(t, centres, mults)
    k = int(round(x * N))
    best = (1.0, None, None)
    for name, E in starts(t, x, centres[1], rng):
        istar = int(np.flatnonzero(E)[-1]) if E.any() else N - 1
        r_old = 0.0
        for _ in range(iters):
            c = solve_fixed_E(Phi, ~E, istar)
            if c is None:
                break
            r, E, istar = ratio_for(Phi @ c, k)
            if r > best[0]:
                best = (r, name, ncomp(E))
            if r <= r_old * (1 + 1e-7):
                break
            r_old = r
    return best


if __name__ == "__main__":
    x = 0.01
    for mults in ([2, 2, 2], [3, 3, 2]):
        n = sum(mults)
        T = cheb_value(n, x)
        for w in (5, 20, 50, 100, 200, 400):
            r, name, nc = run([0.0, w, 2.0 * w], mults, x)
            print(f"lattice3 mult={mults} n={n} x={x} w={w:<4} R={r:.5f} T={T:.5f} R/T={r/T:.4f} "
                  f"best start={name} E-components={nc}", flush=True)
