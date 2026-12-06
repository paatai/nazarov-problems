r"""Route (ii) numerics (constructor_C.md, Sec. 9 and 10.4): the operator T_n on constructor A's sets E_{m,K}.

T_n g(u) = sup { int g k : k = density of sigma + lam_1 U_1 + ... + lam_n U_n, u in [sigma, sigma + sum lam] }
(U_i iid uniform on [0,1]); M_S[g(x_1 + ... + x_n)] = (T_n g)(x_1 + ... + x_n)  (Lemma 9.1).
Kernel averages are exact (B-spline formula, local coordinates):
  int 1_E k = (1/prod lam) sum_{S subset [n]} (-1)^{n-|S|} sum_{[a,b] in E, clipped} [(lam_S - a)_+^n - (lam_S - b)_+^n]/n!.
T_n is estimated from below by random search + Nelder-Mead (so T_n/M values are lower estimates of the sup).
Checks: (a) single strip, n = 2: T_2 1_[0,1](-r) = (2r+1)/(2r^2+2r+1) (constructor_A A15);
        (b) Monte Carlo box averages of 1_E(x+y+z) vs the kernel formula (n = 3);
        (c) sup of T_3/M at gap points of E_{m,K} vs the proven constant 1 + eta_{m,3} of Lemma 9.4,
            and the off-hull bound T_3 <= 3M.
"""
import sys
import itertools
import math
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(17)


def hier(m, K):
    """A's E_{m,K}: 2^K unit intervals; returns sorted endpoint arrays a, b and L_K."""
    a = np.array([0.0])
    L = 1.0
    for _ in range(K):
        a = np.concatenate([a, a + (1 + 1 / m) * L])
        L = (2 + 1 / m) * L
    a.sort()
    return a, a + 1.0, L


class SetE:
    def __init__(self, a, b):
        self.a, self.b = a, b
        self.cum = np.concatenate([[0.0], np.cumsum(b - a)])     # mass before interval k

    def F(self, x):
        """|E n (-inf, x]| for array x."""
        x = np.atleast_1d(np.asarray(x, float))
        k = np.searchsorted(self.a, x, side='right') - 1        # last interval starting <= x
        out = np.zeros_like(x)
        ok = k >= 0
        kk = k[ok]
        out[ok] = self.cum[kk] + np.minimum(x[ok], self.b[kk]) - self.a[kk]
        return out

    def M(self, u):
        """Exact uncentered maximal function of 1_E at u."""
        Fu = self.F(u)[0]
        r = self.b[self.b > u]
        l = self.a[self.a < u]
        vr = (self.F(r) - Fu) / (r - u) if len(r) else np.array([0.0])
        vl = (Fu - self.F(l)) / (u - l) if len(l) else np.array([0.0])
        return max(vr.max(initial=0.0), vl.max(initial=0.0))

    def kern(self, sigma, lam):
        """Exact int 1_E k for k = density of sigma + sum lam_i U_i."""
        lam = np.asarray(lam, float)
        n = len(lam)
        W = lam.sum()
        i0 = np.searchsorted(self.b, sigma, side='right')
        i1 = np.searchsorted(self.a, sigma + W, side='left')
        if i1 <= i0:
            return 0.0
        aa = np.maximum(self.a[i0:i1], sigma) - sigma
        bb = np.minimum(self.b[i0:i1], sigma + W) - sigma
        tot = 0.0
        for S in itertools.product((0, 1), repeat=n):
            ls = float(np.dot(S, lam))
            sgn = (-1) ** (n - sum(S))
            tot += sgn * float(np.sum(np.maximum(ls - aa, 0) ** n - np.maximum(ls - bb, 0) ** n))
        return tot / (math.factorial(n) * float(np.prod(lam)))


def T_est(E, u, n, Lmax, nrand=3000, nref=6):
    """Lower estimate of T_n 1_E(u): random search over (log lam, theta), then Nelder-Mead refinements."""
    def val(x):
        lam = np.exp(x[:n])
        th = min(max(x[n], 0.0), 1.0)
        return E.kern(u - th * lam.sum(), lam)
    lo, hi = np.log(1e-3), np.log(4 * Lmax)
    X = np.column_stack([rng.uniform(lo, hi, size=(nrand, n)), rng.random(nrand)])
    # bias some samples to theta in {0,1} (kernels starting/ending at u) and to nearly-1D kernels
    X[: nrand // 4, n] = 0.0
    X[nrand // 4: nrand // 2, n] = 1.0
    vals = np.array([val(x) for x in X])
    best = vals.max()
    for j in np.argsort(vals)[-nref:]:
        r = minimize(lambda x: -val(x), X[j], method='Nelder-Mead',
                     options=dict(xatol=1e-7, fatol=1e-12, maxiter=1500))
        best = max(best, -r.fun)
    return best


def eta(m, n):
    return (1 + 2 / m) * max(1 + 1 / m + (n - 1) / (m + 2), (1 + 1 / (2 * m)) ** (2 + math.log2(m * n))) - 1


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode in ('all', 'checks'):
        # (a) single strip, n = 2
        E1 = SetE(np.array([0.0]), np.array([1.0]))
        errs = []
        for r in [0.1, 0.5, 1 / math.sqrt(2), 1.0, 2.0, 5.0]:
            t = T_est(E1, -r, 2, 1.0, nrand=1500)
            errs.append(abs(t - (2 * r + 1) / (2 * r * r + 2 * r + 1)))
        print(f"(a) single strip n=2: max |T_2 est - (2r+1)/(2r^2+2r+1)| = {max(errs):.2e}")
        # (b) Monte Carlo box averages of 1_E(x+y+z) vs kernel formula
        a, b, L = hier(2, 3)
        E = SetE(a, b)
        worst = 0.0
        for _ in range(20):
            lam = np.exp(rng.uniform(np.log(0.05), np.log(L), size=3))
            corner = rng.uniform(-L, L, size=3)
            pts = corner + rng.random((400000, 3)) * lam
            s = pts.sum(axis=1)
            k = np.searchsorted(a, s, side='right') - 1
            inE = (k >= 0) & (s <= b[np.maximum(k, 0)])
            mc = inE.mean()
            ex = E.kern(corner.sum(), lam)
            worst = max(worst, abs(mc - ex) / max(np.sqrt(mc * (1 - mc) / 4e5), 1e-4))
        print(f"(b) n=3 box averages, MC vs exact kernel formula: max |diff| / MC std error = {worst:.2f}")
    if mode in ('all', 'hull'):
        # (c) T_3 / M on the hull and off the hull
        npts = int(sys.argv[2]) if len(sys.argv) > 2 else 40
        print("(c)  m  K   max T3/M (hull)  max T2/M (same pts)  proven 1+eta_{m,3}  max T3/M (off hull, bound 3)")
        for m, K in [(2, 6), (4, 6), (8, 5), (16, 5), (64, 4)]:
            a, b, L = hier(m, K)
            E = SetE(a, b)
            gl, gr = b[:-1], a[1:]                       # gaps
            pts = []
            for _ in range(npts):
                g = rng.integers(len(gl))
                pts.append(gl[g] + (gr[g] - gl[g]) * rng.random() ** rng.choice([1, 3]))  # bias toward left end
            r3 = r2 = 0.0
            for u in pts:
                Mu = E.M(u)
                r3 = max(r3, T_est(E, u, 3, L) / Mu)
                r2 = max(r2, T_est(E, u, 2, L) / Mu)
            ro = 0.0
            for _ in range(max(6, npts // 5)):
                u = -L * 10 ** rng.uniform(-3, 1) if rng.random() < 0.5 else L + L * 10 ** rng.uniform(-3, 1)
                ro = max(ro, T_est(E, u, 3, L) / E.M(u))
            print(f"    {m:3d} {K:2d}   {r3:.4f}           {r2:.4f}               {1 + eta(m, 3):.4f}"
                  f"             {ro:.4f}", flush=True)
