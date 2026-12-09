"""Constructor D, rademacher-exponent: systematic version of general_search.py (b = 0, finite model).

N = 10 signs, R = 512 theta-cells, mu = 2^-2 .. 2^-10.  Starts for the alternating minimisation at each mu:
  * product sets (atom of s fixed signs) x (arc), all admissible s;
  * 'k-fold zero' twisted sets: patterns with xi_j = xi_0 eps^j (j <= k) x arc around the zero of (1 + eps z)^k;
  * random functions;
  * continuation: the best function of the previous (larger) mu;
  * basin hopping: the best set found so far with 10% of its cells exchanged at random.
Reported: log of the best ratio ||f||^2 / int_E |f|^2, its quotient by log^2(2/mu), the best product value,
Kth / Kom (numbers of distinct theta- / omega-sections of the best set) and pihat (see general_search.py).
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 general_search2.py > general_search2_out.txt
"""
import sys
import mpmath as mp
import numpy as np
from general_search import setup, Tmat, energies, bottom, alt, product_stats

rng = np.random.default_rng(2026)
N, R = 10, 512
mp.mp.dps = 50


def mp_lambda(E, xi):
    """lambda_min of the quadratic form of E in 50-digit arithmetic (exact cell integrals, grouped by theta-sections)."""
    classes = {}
    for j in range(R):
        if E[:, j].any():
            classes.setdefault(E[:, j].tobytes(), []).append(j)
    T = mp.zeros(N, N)
    for js in classes.values():
        X = E[:, js[0]]
        C = (xi[X].T @ xi[X]).astype(np.int64)
        runs, start = [], js[0]
        for u, v in zip(js, js[1:] + [None]):
            if v != u + 1:
                runs.append((start, u + 1))
                start = v
        B = {}
        for m in range(-(N - 1), N):
            if m == 0:
                B[m] = mp.mpf(len(js)) / R
            else:
                B[m] = sum(mp.expjpi(mp.mpf(2 * m * hi) / R) - mp.expjpi(mp.mpf(2 * m * lo) / R)
                           for lo, hi in runs) / (2j * mp.pi * m)
        for k in range(N):
            for l in range(N):
                T[l, k] += int(C[k, l]) * B[k - l] / mp.mpf(2) ** N
    return min(mp.eigh(T, eigvals_only=True))


def set_from_f(a, xi, b, M):
    en = energies(a / np.linalg.norm(a), xi, b, N)
    E = np.zeros((2 ** N, R), bool)
    E.flat[np.argsort(en, axis=None)[:M]] = True
    return E


def arc_cells(centre, cells):
    c0 = int(round(centre * R - cells / 2.0))
    return np.arange(c0, c0 + cells) % R


def main():
    xi, b, P, kl_m = setup(N, R)
    print(f"N={N} R={R}")
    print("e (mu=2^-e) | best product log ratio (s) | best log ratio | /log^2(2/mu) | winning start | Kth Kom pihat")
    prev_a = None
    for e in range(2, 11):
        mu = 2.0 ** -e
        M = int(round(mu * 2 ** N * R))
        starts = []
        bestP = (np.inf, None)
        for s in range(0, N + 1):
            cells = int(round(mu * 2 ** s * R))
            if 1 <= cells <= R:
                E = np.zeros((2 ** N, R), bool)
                X = np.all(xi[:, :s] == 1.0, axis=1) if s > 0 else np.ones(2 ** N, bool)
                E[np.ix_(X, arc_cells(0.5, cells))] = True
                lam = mp_lambda(E, xi)
                if lam < bestP[0]:
                    bestP = (lam, s)
                starts.append(("prod s=%d" % s, E))
        for k in range(1, 8):
            cells = int(round(mu * 2 ** (k - 1) * R))
            if not (1 <= cells <= R):
                continue
            E = np.zeros((2 ** N, R), bool)
            for eps, centre in [(1.0, 0.5), (-1.0, 0.0)]:
                X = np.all(xi[:, 1:k + 1] == xi[:, [0]] * eps ** np.arange(1, k + 1)[None, :], axis=1)
                E[np.ix_(X, arc_cells(centre, cells))] = True
            if E.sum() == M:
                starts.append(("%d-fold zero" % k, E))
        for t in range(4):
            a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
            starts.append(("random f", set_from_f(a, xi, b, M)))
        if prev_a is not None:
            starts.append(("continuation", set_from_f(prev_a, xi, b, M)))
        def accurate(lam, E):
            return mp_lambda(E, xi) if lam < 1e-11 else mp.mpf(lam)

        results = []
        for name, E0 in starts:
            lam, a, E = alt(E0, N, xi, b, P, kl_m, M)
            results.append((accurate(lam, E), a, E, name))
        lam, a, E, name = min(results, key=lambda t: t[0])
        for hop in range(4):
            E1 = E.copy()
            on = np.flatnonzero(E1)
            off = np.flatnonzero(~E1)
            n_ex = max(1, M // 10)
            E1.flat[rng.choice(on, n_ex, replace=False)] = False
            E1.flat[rng.choice(off, n_ex, replace=False)] = True
            lam1, a1, E1 = alt(E1, N, xi, b, P, kl_m, M)
            lam1 = accurate(lam1, E1)
            if lam1 < lam:
                lam, a, E, name = lam1, a1, E1, "basin hop"
        prev_a = a
        Kth, Kom, pihat = product_stats(E)
        L2 = np.log(2 / mu) ** 2
        lr, lrP = float(mp.log(1 / lam)), float(mp.log(1 / bestP[0]))
        print(f"{e:2d} | {lrP:6.2f} (s={bestP[1]}) | {lr:6.2f} | {lr/L2:5.3f} |"
              f" {name:13s} | {Kth:4d} {Kom:5d} {pihat:6.2f}")
        print("     |a_k| of best f:", " ".join("%.3f" % v for v in np.abs(a)))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
