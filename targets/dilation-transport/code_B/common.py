"""Common numerics for constructor B (dilation-transport, second pass).

Measures: kappa-concave probability densities on a bounded interval K=(al,be), tabulated on a fine grid.
Sets: A = K minus a finite union of open intervals B = U (l_i, r_i).
Closed core: Ac = {x in K\\cl(B): one-sided delta-conditions at x} (exact, piecewise linear constraints).
BB plan: T: mu_C -> mu increasing, C = Ac.
"""
import numpy as np

def M(u, v, t, kappa):
    """power mean M_kappa(u,v;t) = (t u^k + (1-t) v^k)^(1/k)."""
    u = np.asarray(u, float); v = np.asarray(v, float); t = np.asarray(t, float)
    if abs(kappa) < 1e-14:
        return u**t * v**(1 - t)
    return (t * u**kappa + (1 - t) * v**kappa)**(1.0 / kappa)

def phi(u, delta, kappa):
    return M(u, 1.0, delta, kappa)

class Measure:
    def __init__(self, xs, dens):
        xs = np.asarray(xs, float); dens = np.asarray(dens, float)
        self.xs = xs
        cdf = np.concatenate([[0.0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(xs))])
        Z = cdf[-1]
        self.p = dens / Z
        self.cdf = cdf / Z
        self.al, self.be = xs[0], xs[-1]

    def F(self, x):
        return np.interp(x, self.xs, self.cdf)

    def Finv(self, u):
        return np.interp(u, self.cdf, self.xs)

    def dens(self, x):
        return np.interp(x, self.xs, self.p)

    def mass(self, a, b):
        return self.F(b) - self.F(a)

def model_density(kappa, xs):
    """nu_kappa density (1 - kappa x)^(1/kappa - 1) on (0, c_kappa)."""
    if abs(kappa) < 1e-14:
        return np.exp(-xs)
    return np.clip(1 - kappa * xs, 1e-300, None)**(1.0 / kappa - 1)

def kconcave_density(kappa, xs, h):
    """density p = h^(1/gamma), gamma = kappa/(1-kappa) (kappa != 0, 1); p = exp(h) for kappa = 0.
    For 0<kappa<1, h must be concave positive; for kappa<0, h convex positive; kappa=0: h concave."""
    if abs(kappa) < 1e-14:
        hh = h - h.max()
        return np.exp(hh)
    if abs(kappa - 1) < 1e-14:
        return np.ones_like(xs)
    g = kappa / (1 - kappa)
    return np.clip(h, 1e-300, None)**(1.0 / g)

def B_measure_between(Bint, x, y):
    """Lebesgue |B cap (x,y)| for B a sorted list of disjoint open intervals, x<y arrays allowed (scalar here)."""
    tot = 0.0
    for (l, r) in Bint:
        lo = max(l, x); hi = min(r, y)
        if hi > lo:
            tot += hi - lo
    return tot

def core_mask(xgrid, Bint, delta, al, be):
    """Boolean mask of the closed core on xgrid (points in cl(B) are excluded except endpoints handled loosely).
    x in core iff x notin B and for each B-interval (l,r): r > x => |B cap (x,r)| <= delta (r-x),
    l < x => |B cap (l,x)| <= delta (x-l)."""
    Bint = sorted(Bint)
    ls = np.array([b[0] for b in Bint]); rs = np.array([b[1] for b in Bint])
    lens = rs - ls
    csum = np.concatenate([[0.0], np.cumsum(lens)])  # csum[i] = total length of intervals 0..i-1
    ok = np.ones(len(xgrid), bool)
    for k, x in enumerate(xgrid):
        inB = np.any((ls < x) & (x < rs))
        if inB:
            ok[k] = False; continue
        # intervals to the right: indices j with l_j >= x
        jr = np.searchsorted(ls, x, side='left')  # first interval with l >= x
        good = True
        if jr < len(Bint):
            # for i >= jr: |B cap (x, r_i)| = csum[i+1]-csum[jr]
            ii = np.arange(jr, len(Bint))
            lhs = csum[ii + 1] - csum[jr]
            rhs = delta * (rs[ii] - x)
            if np.any(lhs > rhs + 1e-13):
                good = False
        if good:
            jl = np.searchsorted(rs, x, side='right')  # intervals 0..jl-1 have r <= x
            if jl > 0:
                ii = np.arange(0, jl)
                lhs = csum[jl] - csum[ii]
                rhs = delta * (x - ls[ii])
                if np.any(lhs > rhs + 1e-13):
                    good = False
        ok[k] = good
    return ok

def core_mask_fast(xgrid, Bint, delta, al=None, be=None):
    """vectorized version of core_mask (same conditions)."""
    Bint = sorted(Bint)
    ls = np.array([b[0] for b in Bint]); rs = np.array([b[1] for b in Bint])
    n = len(ls)
    csum = np.concatenate([[0.0], np.cumsum(rs - ls)])
    # right: SM[j] = max_{i>=j} (csum[i+1] - delta r_i), SM[n] = -inf
    v = csum[1:] - delta * rs
    SM = np.concatenate([np.maximum.accumulate(v[::-1])[::-1], [-np.inf]])
    # left: PM[j] = max_{i<j} (delta l_i - csum[i]), PM[0] = -inf
    w = delta * ls - csum[:-1]
    PM = np.concatenate([[-np.inf], np.maximum.accumulate(w)])
    x = np.asarray(xgrid, float)
    jr = np.searchsorted(ls, x, side='left')
    jl = np.searchsorted(rs, x, side='right')
    inB = np.zeros(len(x), bool)
    h = np.searchsorted(ls, x, side='left') - 1
    ok_h = h >= 0
    inB[ok_h] = rs[h[ok_h]] > x[ok_h]
    inB &= ~np.isin(x, ls)
    right_ok = SM[jr] - csum[jr] + delta * x <= 1e-13
    left_ok = csum[jl] - delta * x + PM[jl] <= 1e-13
    return (~inB) & right_ok & left_ok

def mask_to_intervals(xgrid, mask):
    """components of the mask as closed intervals [x_start, x_end] (grid resolution)."""
    ints = []
    n = len(mask); k = 0
    while k < n:
        if mask[k]:
            j = k
            while j + 1 < n and mask[j + 1]:
                j += 1
            ints.append((xgrid[k], xgrid[j]))
            k = j + 1
        else:
            k += 1
    return ints

def comb(l, r, delta_c, h, phase='left', buffer_left=0.0, buffer_right=0.0):
    """comb in (l,r): teeth of length delta_c*h in each period of length h; 'left' teeth at the left of periods."""
    out = []
    a = l + buffer_left; b = r - buffer_right
    t = a
    while t < b - 1e-15:
        if phase == 'left':
            tl, tr = t, min(t + delta_c * h, b)
        elif phase == 'right':
            tl, tr = t + (1 - delta_c) * h, min(t + h, b)
        else:
            tl, tr = t + 0.5 * (1 - delta_c) * h, min(t + 0.5 * (1 + delta_c) * h, b)
        if tr > tl:
            out.append((tl, tr))
        t += h
    return out
