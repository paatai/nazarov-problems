"""Paper auditor 1 (v4, confirmation round for revision 1): full-precision facts about the winners of
code_D/general_search2.py (same seed and search as gs2_structure.py), for the merged R10 / F2 text of Section 12.

For each mu = 2^-e: the table row (must equal general_search2_out.txt), k, max_{j>k} |a_j|, the relative error
max_{j<=k} | |a_j| / (c binom(k,j)) - 1 | with c fixed by the l^2 norm, the rotation (in cells) read off from the
coefficient phases and from the centre of the support of X_-, and for the events X_+ / X_- the support (cells over
which the whole event lies in E), its number of runs and its extent (largest distance, in cells, of a cell edge from
1/2 resp. 0).
Run with: OMP_NUM_THREADS=1 nice -n 10 python3 gs2_coeffs_r1.py > gs2_coeffs_r1.txt
"""
import os
import sys
from math import comb

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "../../../targets/rademacher-exponent/code_D"))
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
import general_search2 as g2  # noqa: E402
from general_search import setup, alt, product_stats  # noqa: E402
from gs2_structure import arcs_of  # noqa: E402

N, R = g2.N, g2.R


def report(e, a, E, xi):
    absa = np.abs(a) / np.linalg.norm(a)
    k = int(np.max(np.flatnonzero(absa > 1e-8)))
    tail = float(absa[k + 1:].max()) if k + 1 < N else 0.0
    b = np.array([comb(k, j) for j in range(k + 1)], float)
    b /= np.linalg.norm(b)
    rel = np.abs(absa[:k + 1] / b - 1)
    # rotation from phases: a_j ~ c binom e(-j t)  =>  arg(a_{j+1} conj a_j) ~ -2 pi t
    if k >= 1:
        ph = np.angle(np.sum(a[1:k + 1] * np.conj(a[:k])))
        t_coef = (-ph / (2 * np.pi)) % 1.0
    else:
        t_coef = float("nan")
    out = {}
    for name, eps in (("X+", 1.0), ("X-", -1.0)):
        X = np.all(xi[:, 1:k + 1] == xi[:, [0]] * eps ** np.arange(1, k + 1)[None, :], axis=1)
        allin = E[X, :].all(axis=0)
        anyin = E[X, :].any(axis=0)
        prod = bool(np.array_equal(allin, anyin))
        cells = np.flatnonzero(allin)
        p = R // 2 if eps > 0 else 0
        ext = 0
        for c in cells:
            d = ((c - p + R // 2) % R) - R // 2      # signed offset of cell [c, c+1) from the point p
            ext = max(ext, d + 1 if d >= 0 else -d)
        # circular centre of the support (in cells)
        z = np.exp(2j * np.pi * (cells + 0.5) / R).sum()
        centre = (np.angle(z) / (2 * np.pi) * R) % R
        out[name] = (len(cells), len(arcs_of(allin)), ext, prod, centre)
    t_set = (out["X-"][4] + R / 2) % R - R / 2
    tc = ((t_coef * R) + R / 2) % R - R / 2
    print("  e=%2d k=%d max_{j>k}|a_j|=%.1e rel.err=%s max=%.4f | rotation (cells): set %.2f, phases %.2f"
          % (e, k, tail, " ".join("%.4f" % r for r in rel), rel.max(), t_set, tc))
    for name in ("X+", "X-"):
        n, runs, ext, prod, centre = out[name]
        print("        %s: support %3d cells, %d run(s), extent %2d cells, product on the event: %s"
              % (name, n, runs, ext, prod))
    return rel.max()


def main():
    rng = g2.rng
    xi, b, P, kl_m = setup(N, R)
    rels = {}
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
        if e > 2:
            starts.append(("continuation", g2.set_from_f(prev_a, xi, b, M)))

        def accurate(lam, E):
            return g2.mp_lambda(E, xi) if lam < 1e-11 else mp.mpf(lam)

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
        print("     |a_k| (8 digits):", " ".join("%.8f" % v for v in np.abs(a)))
        rels[e] = report(e, a, E, xi)
        sys.stdout.flush()
    others = [rels[e] for e in rels if e not in (3, 4)]
    print("max relative error: 2^-4: %.4f, 2^-3: %.4f, all others: %.4f (at e=%d)"
          % (rels[4], rels[3], max(others), max((e for e in rels if e not in (3, 4)), key=lambda e: rels[e])))


if __name__ == "__main__":
    main()
