# Curated by Paata Ivanisvili
"""Sanity check for Proposition 5 (evidence only, not used in the proof).

Toy regular rule: P_p(T > n) = n^(-1/2) for all p. Target g(x) = |x - 1/2|, whose local errors at scale n are of order n^(-1/2).
Recursion (5.2) with steps N_j = 4^j, i.e. ratio M_j/M_{j+1} = 2:
   R_{j+1} = R_j + (R_j - sigma_j),  sigma_j = B_D(S_j + c*B*phi(S_j/K)),  S_j = R_j - (I - B_N)^2 R_j,  N = 4n, D = 16n.
Prints max |R_j| with the one-sided correction (c > 0) and without it (c = 0)."""
import numpy as np
from scipy.stats import binom

x = np.linspace(0, 1, 1025)
g = np.abs(x - .5)

def bern(h, N):
    out = np.empty_like(x)
    for i, p in enumerate(x):
        s = np.sqrt(N*p*(1 - p)) + 1
        lo, hi = max(0, int(N*p - 9*s) - 2), min(N, int(N*p + 9*s) + 2)
        k = np.arange(lo, hi + 1)
        out[i] = (np.interp(k/N, x, h)*binom.pmf(k, N, p)).sum()
    return out

def phi(t):
    return np.clip(4*t, -1, 1)

def run(c, B=.3, K=3., steps=7):
    R, res = g.copy(), []
    for j in range(steps):
        n = 4**j
        S1 = bern(R, 4*n)
        S = 2*S1 - bern(S1, 4*n)
        Psi = S + c*B*phi(S/K)
        sigma = bern(Psi, 16*n)
        R = R + (R - sigma)
        res.append(np.abs(R).max())
    return res

if __name__ == '__main__':
    print('n =              ' + ' '.join('%6d' % 4**j for j in range(1, 8)))
    print('no correction    ' + ' '.join('%6.3f' % v for v in run(0.)))
    print('with correction  ' + ' '.join('%6.3f' % v for v in run(2.)))
