"""Structured frequency families; best coefficients via alternating SOCP (core.best_coeffs)."""
import numpy as np, sys, time
from core import best_coeffs, check_sep


def fam_int(N):
    return np.arange(N, dtype=float)


def fam_ingham(N, theta):
    """{-(m+theta)}_{m<N/2} U {n+theta}_{n<N/2}; relative shift 2*theta-1 mod 1."""
    h = N // 2
    return np.sort(np.concatenate([-(np.arange(h) + theta), np.arange(h) + theta]))


def fam_junction(N, gamma, frac=0.5):
    K = int(N * frac)
    return np.concatenate([np.arange(K, dtype=float), np.arange(K, N) + gamma])


def fam_dyadic(N, shifts):
    """blocks [2^k, 2^{k+1}) shifted by cumulative shifts (so twists vary); 1-separated."""
    lam = []
    k = 0
    cum = 0.0
    j = 1
    while len(lam) < N:
        blk = list(range(2 ** k, 2 ** (k + 1)))
        cum += shifts[k % len(shifts)]
        lam += [b + cum for b in blk]
        k += 1
    return np.array(lam[:N], float)


def fam_dilate(N, g):
    return g * np.arange(N, dtype=float)


if __name__ == "__main__":
    which = sys.argv[1]
    Ns = [int(x) for x in sys.argv[2].split(",")]
    par = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
    for N in Ns:
        t0 = time.time()
        if which == "int":
            lam = fam_int(N)
        elif which == "ingham":
            lam = fam_ingham(N, par)
        elif which == "junction":
            lam = fam_junction(N, par)
        elif which == "dyadic":
            lam = fam_dyadic(N, [par, 0.0])
        elif which == "dilate":
            lam = fam_dilate(N, par)
        assert check_sep(lam)
        best = (np.inf, None)
        for b0 in [np.ones(N), (-1.0) ** np.arange(N), np.exp(2j * np.pi * np.random.default_rng(0).random(N))]:
            r, a = best_coeffs(lam, b0=b0)
            if r < best[0]:
                best = (r, a)
        print(which, par, N, round(best[0], 5), "t=%.1f" % (time.time() - t0), flush=True)
