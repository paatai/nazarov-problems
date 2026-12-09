"""Hostile audit B2: brute-force check of single pieces, and of the effect of the periodized windows
used in code_B2/mlb_pieces.py (window replaced by its P-periodization, P = 8N).
    T(v) = int_{D_{a,b}} |sum_{k in R} w(k - v) e(k.t)| dt,  GL quadrature, direct summation over k in R.
Usage: python3 direct_check.py
"""
import numpy as np
from pieces_check import build, betahat, gl_shell


def piece_direct(R, o, v, a, b, n, period=None):
    L1, L2 = 2.0 ** a, 2.0 ** b
    k1 = o[0] + np.arange(R.shape[0])
    k2 = o[1] + np.arange(R.shape[1])

    def win(k, vv, L):
        if period is None:
            return betahat((k - vv) / L)
        # periodization sum_q betahat((k - v + qP)/L), q in [-200, 200]
        q = np.arange(-200, 201)[:, None]
        return betahat((k[None, :] - vv + q * period) / L).sum(axis=0)

    A = R * np.outer(win(k1, v[0], L1), win(k2, v[1], L2))
    t1, w1 = gl_shell(L1, n)
    t2, w2 = gl_shell(L2, n)
    E1 = np.exp(2j * np.pi * np.outer(t1, k1))
    E2 = np.exp(2j * np.pi * np.outer(k2, t2))
    G = E1 @ A @ E2
    return float(np.sum(np.outer(w1, w2) * np.abs(G)))


if __name__ == "__main__":
    cases = [("octagon", 64, (5, 5), (28, 32)), ("octagon", 64, (5, 5), (29, 31)), ("diamond", 64, (5, 5), (31, 31)),
             ("diamond", 64, (5, 5), (32, 32)), ("diamond", 64, (4, 5), (61, 31)), ("diamond", 64, (4, 5), (32, 55)),
             ("square", 64, (5, 5), (27, 27)), ("diamond", 64, (3, 4), (-28, 31)), ("diamond", 64, (3, 5), (32, -7))]
    for kind, N, (a, b), v in cases:
        R, o = build(kind, N)
        ex = [piece_direct(R, o, v, a, b, n) for n in (16, 32)]
        per = piece_direct(R, o, v, a, b, 32, period=8 * N)
        print(f"{kind} N={N} (a,b)=({a},{b}) v={v}: exact window GL16={ex[0]:.4f} GL32={ex[1]:.4f}; "
              f"periodized window (P=8N) GL32={per:.4f}", flush=True)
    # size of the aliasing term at the largest scale L = N/2, P = 8N = 16 L
    for L in (32.0,):
        P = 16 * L
        for j in (0, 16, 32, 64, 96, 128):
            q = np.arange(-400, 401)
            q = q[q != 0]
            alias = betahat((j + q * P) / L).sum()
            print(f"L={L:.0f}, P={P:.0f}, |k-v|={j}: betahat={float(betahat(np.array([j / L]))[0]):.4f}, aliasing term={alias:.4f}")
