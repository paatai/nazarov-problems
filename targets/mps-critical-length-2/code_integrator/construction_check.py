# Curated by Paata Ivanisvili
# Test of Section 3 of the paper (evidence only): the frequencies as exact rational numbers, the real coefficients
# sigma_k (-1)^(i+l) c_i / n_k, gaps, ranks, Lemma 3.1 (a)-(c), and |f(-t)| = |f(t)|, by direct summation over the list.
import itertools
from fractions import Fraction as F
from math import ceil, log, pi, sqrt
import numpy as np

def coeffs(n):
    p = np.ones(n); q = np.convolve(p, p); return np.convolve(q, q)/n**3

def data(alpha, K):
    R = F(0); fr = []; co = []; bl = []; ns = []
    for k in range(1, K+1):
        L = 2**k; b = alpha/k; n = ceil(F(k)/alpha**2); P = L + 1 - b; c = coeffs(n); ns.append(n)
        for i in range(4*n-3):
            for l in range(L):
                fr.append(R + i*P + l); co.append((-1)**(i+l)*c[i]/n); bl.append(k)
        assert fr[-1] == R + (4*n-4)*P + L - 1
        R = R + (4*n-4)*P + L
    return fr, np.array(co), np.array(bl), ns

for alpha, K in [(F(1,2),2),(F(1,2),3),(F(1,2),4),(F(1,3),3)]:
    fr, co, bl, ns = data(alpha, K)
    gaps = {fr[j+1]-fr[j] for j in range(len(fr)-1)}
    assert fr == sorted(fr) and gaps <= {F(1)} | {2-alpha/k for k in range(1, K+1)}
    N = len(fr); M = sum(1/n for n in ns); al = float(alpha)
    W = np.sum(np.abs(co)/np.arange(1, N+1))
    lam = np.array([float(x) for x in fr])
    m = 4000*2**(K-1); t = (np.arange(m)+.5)/m - .5
    parts = np.zeros((K, m), complex)
    for s in range(0, m, 2000):
        E = np.exp(2j*pi*np.outer(t[s:s+2000], lam))
        for k in range(1, K+1): parts[k-1, s:s+2000] = E[:, bl == k] @ co[bl == k]
    best = min(np.mean(np.abs(sum(sg*p for sg, p in zip(sig, parts)))) for sig in itertools.product([1,-1], repeat=K))
    f = sum(parts); sym = np.max(np.abs(np.abs(f) - np.abs(f[::-1])))
    print("alpha", alpha, "K", K, "N", N, "| M>=a^2logK/2:", M >= al**2*log(K)/2, "| W/(M/8) %.2f" % (W/(M/8)),
          "| best int|f| / (2sqrt(M)+16aM) %.3f" % (best/(2*sqrt(M)+16*al*M)), "| symmetry %.1e" % sym, "| quotient %.3f" % (best/W))
