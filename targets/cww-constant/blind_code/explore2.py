"""Exploratory policy iteration for B on [1, sqrt3] (floating point, non-rigorous).

Unknowns: B on a grid of [1, sqrt3]; B = 1 - A^{-1} on [0,1] (paper); B = c Phi on
[sqrt3, inf) with c = B(sqrt3)/Phi(sqrt3) (paper).
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from explore1 import Phi, M, bridge

S3 = np.sqrt(3.0)
tB, AB = bridge(23)


def B01(y):
    return 1.0 - np.interp(y, AB, tB)


def run(N=4000, ntau=6000, iters=30, seed_tau=None):
    x = np.linspace(1.0, S3, N + 1)
    h = x[1] - x[0]
    P3 = Phi(S3)
    # tau grid: dense near zero, up to 0.999
    u = np.linspace(0, 1, ntau + 1)[1:]
    taus = 0.999 * u ** 2
    pol = np.full(N + 1, 0.05) if seed_tau is None else seed_tau.copy()
    B = None
    for it in range(iters):
        # policy evaluation
        rows, cols, vals = [], [], []
        rhs = np.zeros(N + 1)
        rows.append(0); cols.append(0); vals.append(1.0); rhs[0] = 0.5
        for i in range(1, N + 1):
            tau = pol[i]
            sq = np.sqrt(1 - tau * tau)
            rows.append(i); cols.append(i); vals.append(1.0)
            for y in ((x[i] - tau) / sq, (x[i] + tau) / sq):
                if y <= 1.0:
                    rhs[i] += 0.5 * B01(np.array([y]))[0]
                elif y >= S3:
                    rows.append(i); cols.append(N); vals.append(-0.5 * Phi(y) / P3)
                else:
                    k = min(int((y - 1.0) / h), N - 1)
                    w = (y - x[k]) / h
                    rows.append(i); cols.append(k); vals.append(-0.5 * (1 - w))
                    rows.append(i); cols.append(k + 1); vals.append(-0.5 * w)
        A = sp.csr_matrix((vals, (rows, cols)), shape=(N + 1, N + 1))
        B = spla.spsolve(A, rhs)
        c = B[N] / P3

        def V(y):
            out = np.empty_like(y)
            lo = y <= 1.0
            hi = y >= S3
            mid = ~(lo | hi)
            out[lo] = B01(y[lo])
            out[hi] = c * Phi(y[hi])
            out[mid] = np.interp(y[mid], x, B)
            return out

        # policy improvement
        newpol = pol.copy()
        gain = 0.0
        for i in range(1, N + 1):
            cand = np.concatenate([taus, [pol[i]]])
            sq = np.sqrt(1 - cand ** 2)
            val = 0.5 * (V((x[i] - cand) / sq) + V((x[i] + cand) / sq))
            j = np.argmax(val)
            if val[j] > val[-1] + 1e-15:
                newpol[i] = cand[j]
                gain = max(gain, val[j] - val[-1])
        changed = np.sum(newpol != pol)
        pol = newpol
        print(f"it {it} c={c:.12f} changed={changed} maxgain={gain:.3e}", flush=True)
        if changed == 0:
            break
    return x, B, pol, c


if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    x, B, pol, c = run(N=N)
    np.savez("/tmp/pi_%d.npz" % N, x=x, B=B, pol=pol, c=c)
    for xv in np.linspace(1, S3, 23):
        i = int(round((xv - 1) / (x[1] - x[0])))
        tau = pol[i]
        sq = np.sqrt(1 - tau ** 2)
        print(f"x={x[i]:.4f} B={B[i]:.9f} B/Phi={B[i]/Phi(x[i]):.9f} tau={tau:.5f} x-={(x[i]-tau)/sq:.5f} x+={(x[i]+tau)/sq:.5f}")
    print("c =", c)
