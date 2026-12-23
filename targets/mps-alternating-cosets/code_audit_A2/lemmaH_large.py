"""Curated by Paata Ivanisvili
Audit A2, check 6b: Lemma H for W = {0,1,...,n-1}, delta = 1/2, at very large n, where the bound becomes visible.
For s = m+u, |u| < c = 1/8, the product formula gives  pi h(s) = 2c log((m+1)/(n-m)) + log|sin pi(u+c)/sin pi(u-c)| + O(1/(m+1) + 1/(n-m)).
We print n*sum p_m/(m+1) (the Hilbert sum at y = -1) for the weights of the lemma and for equal weights (harmonic sum).  Exact product for n <= 10^6."""
import numpy as np
from scipy.special import gammaln
c = .125; g, gw = np.polynomial.legendre.leggauss(40); x = np.pi / 2 * g; u = c * np.sin(x); w = gw * np.pi / 2 * c * np.cos(x)
f = lambda ph: (np.sqrt(3) / 2) / (.5 + np.cosh(ph / 3)); loc = np.log(np.abs(np.sin(np.pi * (u + c)) / np.sin(np.pi * (u - c))))
def exact(n):
    m = np.arange(n, dtype=float); q = n - 1 - m; tot = np.zeros(n)
    for ui, wi in zip(u, w):
        ph = np.log(abs(ui + c) / abs(ui - c)) + gammaln(m + 1 + ui + c) - gammaln(m + 1 + ui - c) - gammaln(1 + ui + c) + gammaln(1 + ui - c) + gammaln(q + 1 - ui - c) - gammaln(q + 1 - ui + c) - gammaln(1 - ui - c) + gammaln(1 - ui + c)
        tot += wi * f(ph)
    p = tot / tot.sum(); return n * (p / (m + 1)).sum(), n * (1 / (m + 1)).sum() / n, tot.sum() / (np.pi / 6 * n / 4)
def model(L10):
    ln = L10 * np.log(10); s = np.linspace(0, ln, 200001); r = lambda lt: (w[:, None] * f(2 * c * lt[None, :] + loc[:, None])).sum(0)
    small = np.exp(np.minimum(s - ln, -1e-12)); lt = s - ln - np.log1p(-np.minimum(small, 1 - 1e-12)); num = np.trapezoid(r(lt), s); mass = np.pi / 6 / 4; return num / mass, ln
for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6): a, b, ms = exact(n); print("exact  n = 1e%-3d lemma %6.2f   equal weights %6.2f   mass ratio %.5f   model %6.2f" % (round(np.log10(n)), a, b, ms, model(np.log10(n))[0]))
for L in (10, 20, 40, 80, 160): a, b = model(L); print("model  n = 1e%-3d lemma %6.2f   equal weights %6.2f" % (L, a, b))
