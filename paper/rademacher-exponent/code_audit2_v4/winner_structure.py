"""Auditor 2 (v4): replay code_D/general_search2.py for mu = 2^-2 .. 2^-EMAX with the same seeds,
and describe the winning sets (sections, events, coefficient pattern) to check the wording of Section 12,
"Arbitrary sets" (k-fold zero twisted sets, |a_j| vs binom(k, j), extra pieces at mu = 2^-4 and 2^-5).

The loop body is copied from general_search2.main() unchanged, so the random-number streams are the same.
Run:  OMP_NUM_THREADS=1 nice -n 10 python3 winner_structure.py > winner_structure.txt
"""
import sys
from math import comb

import numpy as np

sys.path.insert(0, "/workspace/targets/rademacher-exponent/code_D")
import general_search2 as gs2  # noqa: E402
from general_search import setup, alt, product_stats  # noqa: E402

mp = gs2.mp
N, R = gs2.N, gs2.R
EMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5


def describe(E, a, xi):
    """Print the distinct omega-sections and theta-sections of E, with their weights."""
    rows = {}
    for w in range(E.shape[0]):
        key = tuple(np.nonzero(E[w])[0])
        rows.setdefault(key, []).append(w)
    print("   omega-section classes (number of patterns, number of cells, cell range):")
    for key, ws in sorted(rows.items(), key=lambda t: -len(t[0])):
        if len(key) == 0:
            print(f"      {len(ws):5d} patterns: empty section")
            continue
        print(f"      {len(ws):5d} patterns: {len(key):4d} cells, first {key[0]}, last {key[-1]}")
    cols = {}
    for j in range(E.shape[1]):
        cols.setdefault(tuple(np.nonzero(E[:, j])[0]), []).append(j)
    print("   theta-section classes (number of cells, number of patterns):")
    for key, js in sorted(cols.items(), key=lambda t: -len(t[1])):
        print(f"      {len(js):4d} cells, {len(key):5d} patterns")
    an = np.abs(a) / np.linalg.norm(a)
    k = int(np.sum(an > 1e-3)) - 1
    bino = np.array([comb(k, j) for j in range(k + 1)], float)
    bino /= np.linalg.norm(bino)
    rel = an[:k + 1] / bino
    print(f"   |a_j| = {' '.join('%.3f' % v for v in an[:k + 1])}; binom({k}, j) normalised = "
          f"{' '.join('%.3f' % v for v in bino)}; max |ratio - 1| = {np.max(np.abs(rel - 1)):.3f}")


def main():
    xi, b, P, kl_m = setup(N, R)
    prev_a = None
    for e in range(2, EMAX + 1):
        mu = 2.0 ** -e
        M = int(round(mu * 2 ** N * R))
        starts = []
        bestP = (np.inf, None)
        for s in range(0, N + 1):
            cells = int(round(mu * 2 ** s * R))
            if 1 <= cells <= R:
                E = np.zeros((2 ** N, R), bool)
                X = np.all(xi[:, :s] == 1.0, axis=1) if s > 0 else np.ones(2 ** N, bool)
                E[np.ix_(X, gs2.arc_cells(0.5, cells))] = True
                lam = gs2.mp_lambda(E, xi)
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
                E[np.ix_(X, gs2.arc_cells(centre, cells))] = True
            if E.sum() == M:
                starts.append(("%d-fold zero" % k, E))
        for t in range(4):
            a = gs2.rng.standard_normal(N) + 1j * gs2.rng.standard_normal(N)
            starts.append(("random f", gs2.set_from_f(a, xi, b, M)))
        if prev_a is not None:
            starts.append(("continuation", gs2.set_from_f(prev_a, xi, b, M)))

        def accurate(lam, E):
            return gs2.mp_lambda(E, xi) if lam < 1e-11 else mp.mpf(lam)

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
            E1.flat[gs2.rng.choice(on, n_ex, replace=False)] = False
            E1.flat[gs2.rng.choice(off, n_ex, replace=False)] = True
            lam1, a1, E1 = alt(E1, N, xi, b, P, kl_m, M)
            lam1 = accurate(lam1, E1)
            if lam1 < lam:
                lam, a, E, name = lam1, a1, E1, "basin hop"
        prev_a = a
        Kth, Kom, pihat = product_stats(E)
        lr = float(mp.log(1 / lam))
        print(f"e={e}: log ratio {lr:.2f} (code_D value for comparison), winning start {name}, Kth={Kth}, Kom={Kom}")
        describe(E, a, xi)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
