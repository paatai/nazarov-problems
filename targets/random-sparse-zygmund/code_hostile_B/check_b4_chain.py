"""Hostile check of the deterministic skeleton of Theorem B4 (everything except the Lambda(q) step).

A = A_n uniform N-subset of [n]; D = (D_1, D_2) chosen adversarially (largest (D,L)-cluster) and at random;
E = B^{(D)} for random boxes / 3-grid sets B in T^2; Psi from Lemma B4.0. Checks:
  (i)   T_Psi^A vanishes off the (D,L)-clusters  (block decomposition int Psi|f|^2 = sum_C int Psi|f_C|^2);
  (ii)  per cluster: lambda_min(T_Psi^C) >= lambda_min(T_E^C) - sqrt(#C) ||e||_2   (Cauchy-Schwarz + ||f_C||_4^2 <= sqrt(#C)||f_C||^2);
  (iii) lambda_min(T_E^A) >= min_C lambda_min(T_Psi^C) - ||T_E^A - T_Psi^A||       (Weyl);
  (iv)  lambda_min(T_E^C) >= c_{#C}(mu(E))  ([P, Lemma 2.3]).
Also reports ||T_e^A|| versus ||e||_2, the quantity the Lambda(q) step must control.
"""
import sys
import numpy as np

from hb_common import (random_A, union_fhat, random_partition, partition_cells, gridset_arcs,
                       clusters, c_turan, fejer_weights, arc_fhat)
from check_b40_fejer import psi_spectrum


def gap_set(D, L, n):
    S = set()
    for i in range(-L, L + 1):
        for j in range(-L, L + 1):
            r = i * D[0] + j * D[1]
            if r != 0 and abs(r) < n:
                S.add(r)
    return S


def max_cluster(A, D, L, n):
    return max(len(c) for c in clusters(A, gap_set(D, L, n)))


def box_cuts(rng):
    a = rng.random()
    h = rng.uniform(0.15, 0.85)
    return np.sort(np.array([a % 1.0, (a + h) % 1.0]))


def main():
    rng = np.random.default_rng(7)
    n, p = 3000, 0.6
    A = random_A(n, p, rng)
    N = len(A)
    print(f"n = {n}, p = {p}, N = {N}")
    results = []
    viol = 0
    for L in (2, 4):
        best = (0, None)
        for D1 in range(1, 41):
            for D2 in range(D1 + 1, 81):
                mc = max_cluster(A, (D1, D2), L, n)
                if mc > best[0]:
                    best = (mc, (D1, D2))
        Ds = [best[1]] + [(int(rng.integers(1, n)), -int(rng.integers(1, n))) for _ in range(2)]
        for D in Ds:
            S = gap_set(D, L, n)
            comps = clusters(A, S)
            cid = np.empty(N, dtype=int)
            for t, c in enumerate(comps):
                cid[c] = t
            smax = max(len(c) for c in comps)
            for rep in range(4):
                kind = "box" if rep < 2 else "3grid"
                if kind == "box":
                    cut_list = [box_cuts(rng), box_cuts(rng)]
                    # cell 0 of each partition is [cuts[0], cuts[1]); choose the box cell (0,0) or its complement-type cell
                    Bm = np.zeros((2, 2), dtype=bool)
                    Bm[int(rng.integers(0, 2)), int(rng.integers(0, 2))] = True
                else:
                    cut_list = [random_partition(3, rng), random_partition(3, rng)]
                    Bm = rng.random((3, 3)) < 0.5
                    if not Bm.any():
                        Bm[0, 0] = True
                arcs = gridset_arcs(cut_list, Bm, D)
                muE = sum(b - a for a, b in arcs)
                if muE < 0.05:
                    continue
                spec, _ = psi_spectrum(cut_list, Bm, D, L)
                rs = np.array(sorted(spec.keys()))
                psihat = np.array([spec[int(r)] for r in rs])
                chihat_spec = union_fhat(arcs, rs)
                inner = float(np.real(np.sum(chihat_spec * np.conj(psihat))))
                e2 = np.sqrt(max(muE - 2 * inner + float(np.sum(np.abs(psihat) ** 2)), 0.0))
                diff = A[None, :] - A[:, None]
                TE = union_fhat(arcs, diff)
                TP = np.zeros((N, N), dtype=complex)
                pos = {int(r): t for t, r in enumerate(rs)}
                for i in range(N):
                    for j in range(N):
                        t = pos.get(int(diff[i, j]))
                        if t is not None:
                            TP[i, j] = psihat[t]
                off = np.abs(TP[cid[:, None] != cid[None, :]]).max() if N > 1 else 0.0
                lamE = np.linalg.eigvalsh(TE)[0]
                normTe = np.linalg.norm(TE - TP, 2)
                min_lamPC = np.inf
                worst_ii = np.inf
                worst_iv = np.inf
                for c in comps:
                    c = np.array(c)
                    lP = np.linalg.eigvalsh(TP[np.ix_(c, c)])[0]
                    lE = np.linalg.eigvalsh(TE[np.ix_(c, c)])[0]
                    min_lamPC = min(min_lamPC, lP)
                    worst_ii = min(worst_ii, lP - (lE - np.sqrt(len(c)) * e2))
                    worst_iv = min(worst_iv, lE - c_turan(len(c), muE))
                slack_iii = lamE - (min_lamPC - normTe)
                ok = off < 1e-12 and worst_ii >= -1e-10 and slack_iii >= -1e-10 and worst_iv >= -1e-10
                viol += 0 if ok else 1
                results.append((L, D, kind, muE, smax, e2, lamE, min_lamPC, normTe, off, worst_ii, slack_iii, worst_iv, ok))
    print("L  D               kind   mu(E)  maxC  ||e||_2  lam(E,A)  minC lam(T_Psi^C)  ||T_e^A||  offC   slack(ii)  slack(iii)  slack(iv) ok")
    for r in results:
        L, D, kind, muE, smax, e2, lamE, mlp, nte, off, s2, s3, s4, ok = r
        print(f"{L}  {str(D):15s} {kind:6s} {muE:.3f}  {smax:4d}  {e2:.4f}   {lamE:.4f}    {mlp:.4f}             {nte:.4f}    {off:.0e}  {s2:.2e}   {s3:.2e}   {s4:.2e}  {ok}")
    print(f"violations: {viol} of {len(results)}")
    print("B4 SKELETON CHECK:", "PASS" if viol == 0 else "FAIL")
    return 0 if viol == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
