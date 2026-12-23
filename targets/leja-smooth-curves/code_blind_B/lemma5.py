"""Curated by Paata Ivanisvili
Evidence for Lemma 5 (nothing here is used in the proofs): the largest value of Phi outside the interval (-e^{-1/5}A, e^{-1/5}B), and the
largest quotient Phi / [log(B/xi)+log(min(A,B)/min(A,xi))] for 0 < xi < e^{-1/5}B (the other sign follows from the symmetry)."""
import numpy as np

k = np.exp(-.2); worst1 = -np.inf; worst2 = 0.
for r in np.logspace(-8, 8, 321):          # A = r, B = 1 (homogeneity)
    A, B = r, 1.; al, be = B/(A+B), A/(A+B)
    Phi = lambda x: al*np.log(np.abs(x+A)/np.abs(x))+be*np.log(np.abs(x-B)/np.abs(x))
    out = np.concatenate([k*B*np.logspace(0, 12, 40001), -k*A*np.logspace(0, 12, 40001)])
    with np.errstate(divide='ignore'):
        worst1 = max(worst1, Phi(out).max())
    xi = k*B*np.logspace(-12, -1e-6, 40001)
    den = np.log(B/xi)+np.log(min(A, B)/np.minimum(A, xi)); worst2 = max(worst2, (Phi(xi)/den).max())
print('max of Phi outside the critical interval: %.2e   (E1: must be <= 0)' % worst1)
print('largest quotient in (E2): %.3f' % worst2)
