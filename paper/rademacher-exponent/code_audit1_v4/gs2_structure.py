"""Paper auditor 1 (v4): rerun of code_D/general_search2.py with a dump of the structure of each winning set.

The search itself is copied verbatim from general_search2.main (same seed 2026, same order of random draws), so the
printed table must coincide with code_D/general_search2_out.txt.  After each table row we print, for the best set E:
  * the distinct theta-sections (as events): number of cells, the arcs (cell ranges), P(event), the signs on which the
    event depends, and the allowed relative sign vectors (xi_0 xi_j)_j;
  * the distinct omega-sections: number of patterns, number of cells, arcs;
  * the complex coefficients a_k (normalised).
Run with: OMP_NUM_THREADS=1 nice -n 10 python3 gs2_structure.py > gs2_structure.txt
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "../../../targets/rademacher-exponent/code_D"))
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
import general_search2 as g2  # noqa: E402  (creates g2.rng = default_rng(2026), sets mp.dps = 50)
from general_search import setup, alt, product_stats  # noqa: E402

N, R = g2.N, g2.R


def arcs_of(mask):
    """Runs of True in a cyclic boolean array of length R, as (start, length)."""
    if mask.all():
        return [(0, R)]
    if not mask.any():
        return []
    idx = np.flatnonzero(mask & ~np.roll(mask, 1))
    out = []
    for s in idx:
        L = 0
        while mask[(s + L) % R]:
            L += 1
        out.append((int(s), L))
    return out


def describe_event(X, xi):
    dep = []
    for j in range(N):
        flip = xi.copy()
        flip[:, j] *= -1
        # index of flipped pattern: patterns are itertools.product([1,-1]) in lexicographic order
        bits = (flip < 0).astype(int)
        idx = bits @ (2 ** np.arange(N - 1, -1, -1))
        if np.any(X != X[idx]):
            dep.append(j)
    sym = bool(np.all(X == X[::-1]))  # global flip xi -> -xi reverses the lexicographic order
    rel = sorted({tuple(int(xi[w, 0] * xi[w, j]) for j in dep if j != 0) for w in np.flatnonzero(X)})
    return dep, sym, rel


def dump(E, a, xi):
    cols = {}
    for j in range(R):
        if E[:, j].any():
            cols.setdefault(E[:, j].tobytes(), []).append(j)
    print("   theta-section classes (nonempty): %d" % len(cols))
    for key, js in sorted(cols.items(), key=lambda kv: kv[1][0]):
        X = np.frombuffer(key, dtype=bool)
        mask = np.zeros(R, bool)
        mask[js] = True
        dep, sym, rel = describe_event(X, xi)
        relstr = " ".join("".join("+" if v > 0 else "-" for v in r) for r in rel[:12]) + (" ..." if len(rel) > 12 else "")
        print("     cells=%3d arcs=%s P=%.5f dep=%s flip-sym=%s rel(xi0*xi_j, j in dep\\{0})=[%s]"
              % (len(js), arcs_of(mask), X.mean(), dep, sym, relstr))
    rows = {}
    for w in range(E.shape[0]):
        rows.setdefault(E[w, :].tobytes(), []).append(w)
    print("   omega-section classes (incl. empty): %d" % len(rows))
    for key, ws in sorted(rows.items(), key=lambda kv: -len(kv[1])):
        mask = np.frombuffer(key, dtype=bool)
        print("     patterns=%4d cells=%3d arcs=%s" % (len(ws), int(mask.sum()), arcs_of(mask)))
    an = a / np.linalg.norm(a)
    ph = an / (an[np.argmax(np.abs(an))] / abs(an[np.argmax(np.abs(an))]))
    print("   a_k (phase-normalised): " + " ".join("%+.3f%+.3fi" % (z.real, z.imag) for z in ph if abs(z) > 1e-3))


def main():
    rng = g2.rng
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
                E[np.ix_(X, g2.arc_cells(0.5, cells))] = True
                lam = g2.mp_lambda(E, xi)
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
                E[np.ix_(X, g2.arc_cells(centre, cells))] = True
            if E.sum() == M:
                starts.append(("%d-fold zero" % k, E))
        for t in range(4):
            a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
            starts.append(("random f", g2.set_from_f(a, xi, b, M)))
        if prev_a is not None:
            starts.append(("continuation", g2.set_from_f(prev_a, xi, b, M)))

        def accurate(lam, E):
            return g2.mp_lambda(E, xi) if lam < 1e-11 else mp.mpf(lam)

        results = []
        for name, E0 in starts:
            lam, a, E = alt(E0, N, xi, b, P, kl_m, M)
            results.append((accurate(lam, E), a, E, name))
        lam, a, E, name = min(results, key=lambda t: t[0])
        n_starts = len(starts)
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
        print("   [audit] starts: %d initial + 4 basin hops = %d alternating minimisations" % (n_starts, n_starts + 4))
        dump(E, a, xi)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
