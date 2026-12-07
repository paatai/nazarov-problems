"""Packing constant K_a of Sec. 7 on saved extremizers and on the spine pair:
K_a(R) = (1/v(R)) sum_{Q in Q*(R)} eta_Q^a v(Q),  Q*(R) = {Q strictly inside R : there is an integer i
with max_{Q < J <= R} Lambda_J <= 2^i < Lambda_Q},  Lambda = <v><w>,  eta = <v><w>^{p-1}.
Reported: sup over R, normalized by B1^a, for a = 1/(p-1), the midpoint, and 0.9 * 2/(p-2)."""
import glob
import re
import numpy as np
from conds import averages, all_consts
from search import build


def packing(v, w, p, a):
    X, Y = averages(v), averages(w)
    n = len(X) - 1; best = 0.0
    for l0 in range(n):
        for i0 in range(2 ** l0):
            lam_par = np.array([X[l0][i0] * Y[l0][i0]]); m_par = np.array([-np.inf])
            tot = 0.0
            for k in range(1, n - l0 + 1):
                sl = slice(i0 << k, (i0 + 1) << k)
                Xk, Yk = X[l0 + k][sl], Y[l0 + k][sl]
                par = np.arange(2 ** k) // 2
                m = np.maximum(m_par[par], lam_par[par])
                lam = Xk * Yk
                inQ = np.ceil(np.log2(m)) < np.log2(np.maximum(lam, 1e-300))
                eta = Xk * Yk ** (p - 1)
                tot += float(np.sum(np.where(inQ, eta ** a * Xk, 0.0))) * 2.0 ** (-(l0 + k))
                lam_par, m_par = lam, m
            best = max(best, tot / (X[l0][i0] * 2.0 ** (-l0)))
    return best


def spine(m, a_=1.0, b_=1.0):
    v = np.zeros(2 ** m); v[0] = a_ * 2 ** m
    w = np.zeros(2 ** m); w[0] = b_ * 2 ** m
    return v + 1e-12, w + 1e-12


if __name__ == "__main__":
    for p in (3.0, 4.0):
        for m in (6, 8, 10):
            v, w = spine(m)
            b1 = all_consts(v, w, p)["B1"]
            print(f"spine p={p} m={m}: " + " ".join(
                f"a={a:.3f}:{packing(v, w, p, a) / b1 ** a:.3f}"
                for a in (1 / (p - 1), 0.5 * (1 / (p - 1) + 2 / (p - 2)), 0.9 * 2 / (p - 2))))
    rows = []
    files = sorted(glob.glob("/tmp/cb_n004/best_*.npy")) + sorted(glob.glob("/tmp/cb_n004/mts_*.npy"))
    for f in files:
        mm = re.search(r"_p([\d.]+)_n(\d+)_", f)
        p, n = float(mm.group(1)), int(mm.group(2))
        v, w = build(np.load(f), n)
        b1 = all_consts(v, w, p)["B1"]
        av = (1 / (p - 1), 0.5 * (1 / (p - 1) + 2 / (p - 2)), 0.9 * 2 / (p - 2))
        ks = [packing(v, w, p, a) / b1 ** a for a in av]
        rows.append((f.split("/")[-1], p, n, ks))
        print(f"{f.split('/')[-1]:42s} " + " ".join(f"{k:9.3f}" for k in ks), flush=True)
    for p in sorted({r[1] for r in rows}):
        sel = [r for r in rows if r[1] == p]
        print(f"p={p}: max K over files =", [round(max(r[3][j] for r in sel), 3) for j in range(3)],
              " by depth:", {n: round(max(r[3][0] for r in sel if r[2] == n), 3)
                             for n in sorted({r[2] for r in sel})})
