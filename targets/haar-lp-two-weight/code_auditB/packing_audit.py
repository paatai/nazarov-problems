"""Hostile audit B, killer duty: independent evaluator of the packing constant K_a of constructor B §7.2,
   K_a = sup_R v(R)^{-1} sum_{Q in Q*(R)} eta_Q^a v(Q),
Q in Q*(R) iff Q strictly inside R and some integer i has max_{Q strictly in J subseteq R} Lambda_J <= 2^i < Lambda_Q.
Tests: self-similar plateau family, and a constrained random search.  Evidence only.
"""
import sys
import numpy as np
from ev import avgs, consts, cascade


def K_a(v, w, p, a_list):
    X, Y = avgs(v), avgs(w)
    n = len(X) - 1
    Lam = [X[l] * Y[l] for l in range(n + 1)]
    eta = [X[l] * Y[l] ** (p - 1) for l in range(n + 1)]
    vol = [X[l] * 2.0 ** -l for l in range(n + 1)]
    best = {a: 0.0 for a in a_list}
    for l0 in range(n):
        acc = {a: np.zeros(2 ** l0) for a in a_list}
        m = np.repeat(Lam[l0], 2)
        for l in range(l0 + 1, n + 1):
            if l > l0 + 1:
                m = np.repeat(np.maximum(m, Lam[l - 1]), 2)
            inq = np.ceil(np.log2(m) - 1e-12) < np.log2(Lam[l]) - 1e-12
            for a in a_list:
                contrib = np.where(inq, eta[l] ** a * vol[l], 0.0)
                acc[a] += contrib.reshape(2 ** l0, -1).sum(axis=1)
            if l < n:
                pass
        for a in a_list:
            best[a] = max(best[a], float((acc[a] / vol[l0]).max()))
    return best


def selfsim(n, alpha, beta):
    """left child: X(1+alpha), Y(1-beta); right child: X(1-alpha), Y(1+beta)."""
    v = np.ones(1); w = np.ones(1)
    for l in range(n):
        nv = np.empty(2 ** (l + 1)); nw = np.empty(2 ** (l + 1))
        nv[0::2] = v * (1 + alpha); nv[1::2] = v * (1 - alpha)
        nw[0::2] = w * (1 - beta); nw[1::2] = w * (1 + beta)
        v, w = nv, nw
    return v, w


def normalized(c, p):
    C = c["B1"]; pp = p / (p - 1)
    out = dict(B2=c["B2"] / C, B3=c["B3"] / C ** (1 / (p - 1)), B4=c["B4"] / C, B5=c["B5"] / C ** (1 / (p - 1)))
    if p > 2:
        out["LT"] = c["LT"] / C ** (2 / (p - 2)); out["MT"] = c["MT"] / C ** (2 / (p - 2))
    return out


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "ss"
    if part == "ss":
        for p in (3.0, 4.0):
            a1 = 1 / (p - 1); a3 = 0.95 * 2 / (p - 2); a2 = 0.5 * (a1 + 2 / (p - 2))
            print(f"p={p}: a in ({a1:.3f}, {a2:.3f}, {a3:.3f})")
            for alpha in (0.6, 0.3, 0.15):
                beta = 1 - (1 + alpha) ** (-1 / (p - 1))  # eta constant along the left chain
                for n in (8, 11, 13):
                    v, w = selfsim(n, alpha, beta)
                    c = consts(v, w, p); nz = normalized(c, p)
                    K = K_a(v, w, p, [a1, a2, a3])
                    C = c["B1"]
                    print(f"  alpha={alpha:.2f} beta={beta:.3f} n={n:2d} | B2..B5 = {nz['B2']:.2f} {nz['B3']:.2f} "
                          f"{nz['B4']:.2f} {nz['B5']:.2f} LT={nz['LT']:.3f} MT={nz['MT']:.3f} | K_a/C^a = "
                          f"{K[a1] / C ** a1:.2f} {K[a2] / C ** a2:.2f} {K[a3] / C ** a3:.2f}")
    elif part == "search":
        p = float(sys.argv[2]); n = int(sys.argv[3]); iters = int(sys.argv[4]); seed = int(sys.argv[5])
        a1 = 1 / (p - 1); a2 = 0.5 * (a1 + 2 / (p - 2))
        rng = np.random.default_rng(seed)
        m = 2 ** n - 1

        def build(x):
            v = np.ones(1); w = np.ones(1); k = 0
            for l in range(n):
                tv = 0.98 * np.tanh(x[k:k + 2 ** l]); tw = 0.98 * np.tanh(x[m + k:m + k + 2 ** l]); k += 2 ** l
                nv = np.empty(2 ** (l + 1)); nw = np.empty(2 ** (l + 1))
                nv[0::2] = v * (1 + tv); nv[1::2] = v * (1 - tv); nw[0::2] = w * (1 + tw); nw[1::2] = w * (1 - tw)
                v, w = nv, nw
            return v, w

        def obj(x):
            v, w = build(x)
            c = consts(v, w, p); nz = normalized(c, p); C = c["B1"]
            K = K_a(v, w, p, [a1, a2])
            pen = sum(max(0.0, nz[k] - 10.0) for k in ("B2", "B3", "B4", "B5"))
            return K[a2] / C ** a2 - 10 * pen, K, nz, C

        x = 0.3 * rng.standard_normal(2 * m); fx, Kx, nzx, Cx = obj(x); sig = 0.3
        for it in range(iters):
            y = x + sig * rng.standard_normal(2 * m)
            fy, Ky, nzy, Cy = obj(y)
            if fy > fx:
                x, fx, Kx, nzx, Cx = y, fy, Ky, nzy, Cy; sig *= 1.1
            else:
                sig *= 0.98
            sig = min(max(sig, 0.02), 1.0)
        print(f"search p={p} n={n} seed={seed}: K_a2/C^a2={Kx[a2] / Cx ** a2:.3f} K_a1/C^a1={Kx[a1] / Cx ** a1:.3f} "
              f"(a1={a1:.3f}, a2={a2:.3f}); normalized B2..B5={nzx['B2']:.2f},{nzx['B3']:.2f},{nzx['B4']:.2f},"
              f"{nzx['B5']:.2f}; LT={nzx['LT']:.2f} MT={nzx['MT']:.2f}")
