# Curated by Paata Ivanisvili
"""Leja sequence on the boundary of the square [-1,1]^2 (tau = 1, start at a corner or at an interior point of a side), n <= 1000.
Output: M_n = log(||w_n||/c^n) and max_k A_{n,k}, A_{n,k} = log(||w_n||/|w_n'(x_k)|), at dyadic n, and the maxima over all n so far.  Evidence only."""
import numpy as np, sys
from math import gamma, pi, log
def grid(M):
    u = (np.arange(M)+0.5)/M                      # graded towards both ends of a side: spacing ~ r^(1/3) (density of the equilibrium measure is r^(-1/3))
    s = np.where(u < .5, (2*u)**1.5/2, 1-(2*(1-u))**1.5/2)*2-1
    s = np.concatenate([[-1.0], s]); return np.concatenate([s-1j, 1+1j*s, -s+1j, -1-1j*s])
z = grid(int(sys.argv[2]) if len(sys.argv) > 2 else 12000); N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; c = 2*gamma(.25)**2/(4*pi**1.5)
for start in (0, len(z)//8+37):
    L = np.zeros(len(z)); X = []; d = np.zeros(N+1); best = (-9, 0); bm = 0; i = start; out = []
    for n in range(N):
        x = z[i]; a = np.abs(z-x)
        if X:
            r = np.log(np.abs(np.array(X)-x)); d[:n] += r; d[n] = r.sum()
        X.append(x)
        with np.errstate(divide='ignore'): L += np.log(a)
        i = int(np.argmax(L)); nn = n+1; M = L[i]-nn*log(c); A = L[i]-d[:nn].min(); k = int(d[:nn].argmin()); bm = max(bm, M)
        if A > best[0]: best = (A, nn, k, X[k])
        if nn in (8, 16, 32, 64, 128, 256, 512, 1000) or nn == N: out.append("n=%4d M_n=%.2f max_{m<=n}M_m=%.2f max_k A=%.2f (running max %.2f at n=%d, k=%d, x_k=%.4f%+.4fi)" % (nn, M, bm, A, *best[:3], best[3].real, best[3].imag))
    print("start", z[start]); print("\n".join(out), flush=True)
