# Curated by Paata Ivanisvili
# Test of the decisive uniformity (evidence only): for b = alpha/k, n = ceil(k/alpha^2), L = 2^k the integral of |v_k| over I
# stays bounded by 16 alpha for all k (Lemma 2.2(b) with the parameters of Section 3), and int |u_k|^2 <= 4 n_k.
# For comparison: a fixed jump b = 1/2, where int |v| grows like log L.
import numpy as np
from math import ceil, pi, log
x, w = np.polynomial.legendre.leggauss(24)
def integrals(L, n, b):
    P = L + 1 - b
    # nodes in y - m on [-1/2, 1/2], refined near 0 at the scale 1/n
    e = np.unique(np.concatenate([[-.5], -np.geomspace(.5, .02/n, 24), [0], np.geomspace(.02/n, .5, 24), [.5]]))
    z = np.concatenate([(e[i]+e[i+1])/2 + (e[i+1]-e[i])/2*x for i in range(len(e)-1)])
    W = np.concatenate([(e[i+1]-e[i])/2*w for i in range(len(e)-1)])
    s = np.sin(pi*z); D = np.where(np.abs(s) < 1e-15, n, (np.sin(pi*n*z)/np.where(np.abs(s) < 1e-15, 1, s))**4/n**3)
    V = U = 0.0
    for m0 in range(0, L//2 + 2, 4096):
        m = np.arange(m0, min(m0 + 4096, L//2 + 2))[:, None]
        tau = (m + z[None, :] - b/2)/P; ok = (tau >= 0) & (tau <= .5)
        t = np.where(ok, tau, .25)
        E = np.abs(np.sin(pi*L*t))/np.maximum(np.sin(pi*t), 1e-300); E = np.where(t*L < 1e-9, L, E)
        g = D[None, :]
        V += np.sum(np.where(ok, g*np.maximum(E - pi/2, 0), 0)*W)/P; U += np.sum(np.where(ok, (g*np.minimum(E, pi/2))**2, 0)*W)/P
    return 2*U, 2*V
for al in [1/2, 1/4, 1/8]:
    print("alpha = %.3f: " % al + "  ".join("k=%d: %.4f (%.2f)" % (k, *(lambda r: (r[1]/al, r[0]/(4*ceil(k/al**2))))(integrals(2**k, ceil(k/al**2), al/k))) for k in (2,4,6,8,10,12,14,16)))
print("  entries: int|v_k|/alpha (bound 16), in brackets int|u_k|^2/(4 n_k) (bound 1)")
print("fixed b = 1/2, n = 16: " + "  ".join("k=%d: %.3f" % (k, integrals(2**k, 16, .5)[1]) for k in (4,6,8,10,12,14,16)))
