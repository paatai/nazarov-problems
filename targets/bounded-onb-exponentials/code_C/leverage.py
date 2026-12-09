"""Is H = P_{n-1} + e^{i Lam t} P_{n-1} (W_3, Lam = 3D/2) close to containing P_{n-1+M}?
For k >= n, lev_k = |Pi_H U_k|^2 = |Pi_R U_k|^2 (U_k is orthogonal to P_{n-1}), computed from an orthonormal basis of
R = column space of Xb (rows k >= n of the cross-Gram columns), via SVD in double precision.  dist(U_k, H)^2 = 1 - lev_k.
Also: principal angles between the bad subspace R_b = span{rho_j : s_j < 1/2} and span{U_n..U_{n+M-1}}.
Evidence only.  Usage: python3 leverage.py n1,n2 r1,r2"""
import sys, os
import numpy as np
from bad_subspace_svd import build_Xb

def run(n, D):
    Xb, Xt, K = build_Xb(n, D)
    Usv, s, Vh = np.linalg.svd(Xb, full_matrices=False)
    lev = (np.abs(Usv) ** 2).sum(axis=1)          # row k-n
    bad = s < 0.5
    nb = int(bad.sum())
    Ub = Usv[:, bad]
    res = {"n": n, "D/n": D / n, "nbad": nb, "lev": lev, "s": s}
    ang = {}
    for M in (nb, int(1.5 * nb) + 1, 2 * nb, 3 * nb, 4 * nb):
        if M == 0:
            continue
        # cosines of principal angles between span(Ub) and span(e_0..e_{M-1}) (coordinates k = n..n+M-1)
        sv = np.linalg.svd(Ub[:M, :], compute_uv=False)
        ang[M] = sv.min() if sv.size else 0.0
    res["ang"] = ang
    return res

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1].split(",")]
    rs = [float(a) for a in sys.argv[2].split(",")]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "leverage.txt")
    with open(path, "a") as f:
        def say(x):
            print(x, flush=True); f.write(x + "\n")
        for n in ns:
            for r in rs:
                o = run(n, r * n)
                lev = o["lev"]
                d = np.sqrt(np.maximum(0, 1 - lev))
                say(f"n={n} D/n={r} nbad={o['nbad']}  dist(U_(n+j),H) j=0..: " +
                    " ".join(f"{x:.1e}" for x in d[:min(len(d), 3 * o['nbad'] + 6)]))
                say("   min cos principal angle(R_b, span U_n..U_{n+M-1}) for M = " +
                    ", ".join(f"{M}: {v:.3f}" for M, v in o["ang"].items()))
