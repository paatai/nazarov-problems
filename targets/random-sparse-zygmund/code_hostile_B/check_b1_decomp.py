"""Hostile check of the deterministic decomposition (3.1) in the proof of Theorem B1, and of the scale of n_1.

Fixed E (union of random arcs, drawn before A_n), A = A_n.  For a threshold tau:
  S = {0<|r|<n : |hat chi_E(r)| >= tau},  B = block-diagonal part of T_E^A over the S-clusters,
  H_A = T_E^A with the entries a'-a in S u {0} removed,  W = within-cluster part of H_A.
Checks: T_E^A = B + H_A - W exactly; ||W|| <= (s-1) tau; lambda_min(B) >= c_{s}(mu(E));
        lambda(E,A) >= lambda_min(B) - ||H_A|| - ||W||  (the inequality (3.1) before inserting the bounds).
Also prints the size of n at which the explicit bound of Theorem B1 becomes non-trivial (p = 0.6, s = s_1 = 2).
"""
import sys
import numpy as np

from hb_common import random_A, union_fhat, clusters, c_turan


def main():
    rng = np.random.default_rng(11)
    n, p = 4000, 0.6
    viol = 0
    print(f"n = {n}, p = {p}")
    print("set   mu(E)   tau     #S   maxC  lam(E,A)  lam_min(B)  c_maxC(mu)  ||H_A||   ||W||  (s-1)tau  slack(3.1)  ||T-B-H+W||  ok")
    for trial in range(6):
        k = int(rng.integers(2, 9))
        starts = np.sort(rng.random(k))
        gaps = np.diff(np.append(starts, starts[0] + 1.0))
        lens = gaps * rng.uniform(0.1, 0.7, size=k)
        arcs = [(float(a), float(a + l)) for a, l in zip(starts, lens)]
        muE = float(sum(lens))
        A = random_A(n, p, rng)
        N = len(A)
        rr = np.arange(1, n)
        fh = union_fhat(arcs, rr)
        diff = A[None, :] - A[:, None]
        T = union_fhat(arcs, diff)
        lamE = np.linalg.eigvalsh(T)[0]
        for tau in (0.02, 0.05, 0.1):
            Spos = rr[np.abs(fh) >= tau]
            S = set(Spos.tolist()) | set((-Spos).tolist())
            comps = clusters(A, S)
            cid = np.empty(N, dtype=int)
            for t, c in enumerate(comps):
                cid[c] = t
            same = cid[:, None] == cid[None, :]
            inS = np.isin(diff, list(S)) | (diff == 0)
            Bm = np.where(same, T, 0)
            H = np.where(inS, 0, T)
            W = np.where(same, H, 0)
            resid = np.abs(T - (Bm + H - W)).max()
            smax = max(len(c) for c in comps)
            lamB = min(np.linalg.eigvalsh(T[np.ix_(c, c)])[0] for c in map(np.array, comps))
            nH = np.linalg.norm(H, 2)
            nW = np.linalg.norm(W, 2)
            slack = lamE - (lamB - nH - nW)
            cT = c_turan(smax, muE)
            ok = resid < 1e-13 and nW <= (smax - 1) * tau + 1e-12 and lamB >= cT - 1e-12 and slack >= -1e-12
            viol += 0 if ok else 1
            print(f"{trial:3d}   {muE:.3f}  {tau:.2f}  {len(S):5d}  {smax:4d}  {lamE:.4f}   {lamB:.4f}     {cT:.2e}   {nH:.4f}  {nW:.4f}  {(smax-1)*tau:.4f}   {slack:.2e}    {resid:.1e}     {ok}")
    print(f"violations: {viol}")

    # Scale of n_1 in Theorem B1 (B = 1, p = 0.6, s = s_1 = 2, m = 1/4): smallest n = 10^x with
    #   (i) cluster term s!(256 L^3/c^2)^s n^{p - s(1-p)} <= 1/2 and (ii) 8 sqrt(2 delta') L^{3/2} <= c/8.
    m, s, Bc = 0.25, 2, 1.0
    c = c_turan(s, m)
    first_i = first_ii = None
    for x in np.arange(2, 400, 0.5):
        logn = x * np.log(10)
        Ln = np.log(12) + (2 + 2 * Bc) * logn
        log_term = np.log(2.0) + s * (np.log(256) + 3 * np.log(Ln) - 2 * np.log(c)) + (p - s * (1 - p)) * logn
        if first_i is None and log_term <= np.log(0.5):
            first_i = x
        dprime = 2 * np.exp((p - 1) * logn)
        if first_ii is None and 8 * np.sqrt(2 * dprime) * Ln ** 1.5 <= c / 8:
            first_ii = x
    print(f"Theorem B1 constants, p=0.6, m=1/4, s=2, B=1: c_s(m) = {c:.3e};"
          f" cluster term <= 1/2 needs n >= 10^{first_i}; Bernstein term <= c/8 needs n >= 10^{first_ii}")
    return 0 if viol == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
