"""Trapezoid maximal operator T (the strong maximal function of a diagonal set).

For G(x,y) = g(y-x):  M_S G(x,y) = T g(y-x),  T g(u) = sup { int g k : k = unif[s,s+lam]*unif[0,mu],
u in [s, s+lam+mu] }.  Decomposition (constructor_A.md, Part II):
   T g(u) = max( M g(u), Kl g(u), Kr g(u) ),
   Kl g(u) = sup_{a,b>0} E g(u + aU + bV)   (u = left end of the support),  Kr = mirror image.
For g = 1_E (E a finite union of intervals) Kl is evaluated as
   E g(u+aU+bV) = [Psi(a+b) - Psi(a) - Psi(b)]/(ab),  Psi(t) = int_0^t (G(u+v)-G(u)) dv,
with G the distribution function of 1_E; local coordinates avoid cancellation.
"""
import numpy as np
from scipy.optimize import minimize


class Local:
    """Components of E to the right of u, in coordinates v = x - u (clipped at 0)."""

    def __init__(self, a, b, u):
        keep = b > u
        A = np.maximum(a[keep] - u, 0.0)
        B = b[keep] - u
        self.A, self.B = A, B
        w = B - A
        mid = 0.5 * (A + B)
        self.W = np.concatenate([[0.0], np.cumsum(w)])
        self.WM = np.concatenate([[0.0], np.cumsum(w * mid)])
        self.n = len(A)

    def psi(self, t):
        t = np.asarray(t, float)
        if self.n == 0:
            return np.zeros_like(t)
        k = np.searchsorted(self.B, t, side='right')   # components with B_j <= t
        val = t * self.W[k] - self.WM[k]
        kk = np.minimum(k, self.n - 1)
        part = np.where((k < self.n) & (self.A[kk] < t), 0.5 * (t - self.A[kk]) ** 2, 0.0)
        return val + part

    def Q(self, a, b):
        return (self.psi(a + b) - self.psi(a) - self.psi(b)) / (a * b)


def kleft(a, b, u, scale_hi, scale_lo, ngrid=90, refine=3):
    """sup_{a',b'} E 1_E(u + a'U + b'V) by log-grid search + Nelder-Mead refinement."""
    L = Local(a, b, u)
    if L.n == 0:
        return 0.0
    g = np.exp(np.linspace(np.log(scale_lo), np.log(scale_hi), ngrid))
    AA, BB = np.meshgrid(g, g, indexing='ij')
    mask = AA <= BB
    aa, bb = AA[mask], BB[mask]
    q = L.Q(aa, bb)
    best = q.max()
    order = np.argsort(q)[::-1][:refine]
    f = lambda z: -L.Q(np.exp(z[0]), np.exp(z[1]))
    for o in order:
        z0 = np.array([np.log(aa[o]), np.log(bb[o])])
        r = minimize(f, z0, method='Nelder-Mead',
                     options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 4000})
        best = max(best, -r.fun)
    return best


def M1d(a, b, u):
    """Uncentered 1D maximal function of 1_E at a point u outside E (exact)."""
    W = np.cumsum(b - a)
    We = W - (b - a)
    k = np.searchsorted(b, u)
    Fx = W[k - 1] if k > 0 else 0.0
    mr = np.max((W[k:] - Fx) / (b[k:] - u)) if k < len(a) else 0.0
    ml = np.max((Fx - We[:k]) / (u - a[:k])) if k > 0 else 0.0
    return max(mr, ml), ml, mr


def T_at(a, b, u, scale_lo=None, ngrid=90):
    """(T 1_E(u), M 1_E(u), Kl, Kr) at a point u outside E."""
    H = b[-1] - a[0]
    dist = min(np.min(np.abs(a - u)), np.min(np.abs(b - u)))
    hi = 4.0 * (H + abs(u - 0.5 * (a[0] + b[-1])) + 1.0)
    lo = scale_lo if scale_lo is not None else max(1e-4 * dist, 1e-7)
    kl = kleft(a, b, u, hi, lo, ngrid)
    kr = kleft(-b[::-1], -a[::-1], -u, hi, lo, ngrid)
    m, _, _ = M1d(a, b, u)
    return max(m, kl, kr), m, kl, kr
