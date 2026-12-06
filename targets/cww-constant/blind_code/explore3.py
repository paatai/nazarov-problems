"""Exploratory value iteration in the value variable s (inverse function G = B^{-1}).

Constraint: G((s+t)/2) >= M[G(s), G(t)] for all s,t; G least.  Dyadic grid s_k = k/2^n.
G(1-t) = A(t) on [1/2,1] (paper);  G(s) = Psi(s/c) for s <= c*Phi(sqrt3) (paper), c updated.
Floating point; exploration only.
"""
import sys
import numpy as np
from scipy.special import erfc, erfcinv
from explore1 import Phi, M, bridge

S3 = np.sqrt(3.0)
P3 = Phi(S3)


def Psi(u):
    return np.sqrt(2.0) * erfcinv(u / np.sqrt(np.pi / 2))


def Mext(a, b):
    """M[a,b] with a=inf allowed (limit 1 for finite b)."""
    out = np.where(np.isinf(a), 1.0, M(np.where(np.isinf(a), 0.0, a), b))
    return out


def run(n=12, sweeps=400, freeze=True, tol=1e-14, verbose=True):
    K = 2 ** n
    s = np.arange(K + 1) / K
    t, A = bridge(n)  # A on k/2^n, k=0..K/2
    G = np.empty(K + 1)
    half = K // 2
    G[half:] = A[::-1]  # G(1 - t) = A(t)
    G[0] = np.inf
    G[1:half] = 1.0
    c = 1.28
    best_j = np.zeros(K + 1, dtype=int)
    for sw in range(sweeps):
        Gold = G.copy()
        kfree0 = 1
        if freeze:
            sstar = c * P3
            kf = np.arange(1, half)
            fr = s[kf] <= sstar
            G[kf[fr]] = Psi(s[kf[fr]] / c)
            kfree0 = int(kf[fr][-1]) + 1 if fr.any() else 1
        for k in range(kfree0, half):
            j = np.arange(1, k + 1)
            vals = Mext(G[k - j], G[k + j])
            m = np.argmax(vals)
            if vals[m] > G[k]:
                G[k] = vals[m]
            best_j[k] = j[m]
        # update c from B(sqrt3): find s with G(s) = sqrt3 (G decreasing)
        idx = np.where(G[1:half] <= S3)[0]
        if len(idx):
            k1 = idx[0] + 1
            # interpolate between k1-1 and k1
            g0, g1 = G[k1 - 1], G[k1]
            w = (g0 - S3) / (g0 - g1) if np.isfinite(g0) else 1.0
            sB = s[k1 - 1] + w / K
            cnew = sB / P3
        else:
            cnew = c
        diff = np.nanmax(np.abs(np.where(np.isinf(G), 0, G - Gold)))
        if verbose and (sw % 20 == 0):
            print(sw, diff, cnew, flush=True)
        c = cnew
        if diff < tol:
            break
    return s, G, best_j, c


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    s, G, bj, c = run(n=n)
    K = 2 ** n
    np.savez("/tmp/g_%d.npz" % n, s=s, G=G, bj=bj, c=c)
    print("c =", c)
    for frac in np.linspace(0.13, 0.5, 38):
        k = int(round(frac * K))
        j = bj[k]
        print(f"s={s[k]:.5f} G={G[k]:.6f} B/Phi={s[k]/Phi(G[k]):.8f} split s-={s[k-j]:.5f} (G={G[k-j]:.4f}) s+={s[k+j]:.5f} (G={G[k+j]:.4f}) d={j/K:.5f}")
