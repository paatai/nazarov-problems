"""Exact one-dimensional computations for unions of disjoint closed intervals.

E = union_k [a_k, b_k] (sorted, disjoint).  For 0 < s < 1 the level sets of the
one-sided maximal functions are computed exactly on every gap:

  M_R 1_E(x) = max_{j right of x} |E cap [x,b_j]| / (b_j - x)
  M_L 1_E(x) = max_{i left of x}  |E cap [a_i,x]| / (x - a_i)

(on a gap the sup over interval endpoints is attained at an endpoint of a component).
On the gap (b_k, a_{k+1}):  {M_R > s} = (c_R, a_{k+1}),  {M_L > s} = (b_k, c_L) with
  c_R = F_k/s + min_{j>k} (b_j - F_j/s),   c_L = F_k/s + max_{i<=k} (a_i - Fexcl_i/s),
F_j = |E cap (-inf, b_j]|, Fexcl_i = |E cap (-inf, a_i]|.
"""
import numpy as np


def hier_set(m, K, N=2):
    """Hierarchical set: level-K clusters are unit intervals; a cluster of order i+1 is N
    clusters of order i separated by gaps of length L_i/m.  Returns endpoint arrays (a, b)."""
    a = np.array([0.0])
    b = np.array([1.0])
    L = 1.0
    for _ in range(K):
        shift = L * (1.0 + 1.0 / m)
        a = np.concatenate([a + j * shift for j in range(N)])
        b = np.concatenate([b + j * shift for j in range(N)])
        L = N * L + (N - 1) * L / m
    return a, b


def densities(m, K, N=2):
    """d_i = density of an order-i cluster (d_0 = 1); d_i = (1 + (N-1)/(N m))^{-i}."""
    return np.array([(1.0 + (N - 1.0) / (N * m)) ** (-i) for i in range(K + 1)])


class IntervalSet:
    def __init__(self, a, b):
        self.a = np.asarray(a, float)
        self.b = np.asarray(b, float)
        w = self.b - self.a
        self.w = w
        self.Fincl = np.cumsum(w)
        self.Fexcl = self.Fincl - w
        self.E = self.Fincl[-1]
        self.n = len(w)

    def level_measures(self, s):
        """Exact measures for 0<s<1: returns dict with |{M_R>s}|, |{M_L>s}|, |{M>s}|,
        |A_s| where A_s = {M_L>s} cap {M_R>s}."""
        a, b, Fi, Fe, n = self.a, self.b, self.Fincl, self.Fexcl, self.n
        valsR = b - Fi / s
        sufmin = np.minimum.accumulate(valsR[::-1])[::-1]
        valsL = a - Fe / s
        premax = np.maximum.accumulate(valsL)
        tot = {}
        if n > 1:
            lo = b[:-1]
            hi = a[1:]
            cR = Fi[:-1] / s + sufmin[1:]
            cL = Fi[:-1] / s + premax[:-1]
            left_R = np.maximum(cR, lo)
            right_L = np.minimum(cL, hi)
            lenR = np.clip(hi - left_R, 0.0, None)
            lenL = np.clip(right_L - lo, 0.0, None)
            ov = np.clip(right_L - left_R, 0.0, None)
            sR, sL, sov = lenR.sum(), lenL.sum(), ov.sum()
        else:
            sR = sL = sov = 0.0
        tailL = max(a[0] - sufmin[0], 0.0)              # x < a_0: only M_R is nonzero
        tailR = max(self.E / s + premax[-1] - b[-1], 0.0)  # x > b_{n-1}: only M_L
        tot['R'] = self.E + sR + tailL
        tot['L'] = self.E + sL + tailR
        tot['A'] = self.E + sov
        tot['M'] = self.E + sR + sL - sov + tailL + tailR
        return tot

    def lp_norm_p(self, p, s_low=None, nv=200001):
        """||M 1_E||_p^p = p int_0^1 s^{p-1} |{M>s}| ds.  On (0, s_low] the level set is the
        single interval (b_{n-1}-E/s, a_0+E/s) (checked), integrated exactly; on (s_low,1)
        composite Simpson in v = -log s."""
        H = self.b[-1] - self.a[0]
        if s_low is None:
            s_low = 1e-3 * self.E / H
        mu_low = self.level_measures(s_low)['M']
        exact_low = 2 * self.E / s_low - H
        assert abs(mu_low - exact_low) < 1e-9 * exact_low, (mu_low, exact_low)
        part0 = 2 * self.E * p * s_low ** (p - 1) / (p - 1) - H * s_low ** p
        V = -np.log(s_low)
        v = np.linspace(0.0, V, nv)
        s = np.exp(-v)
        f = np.empty(nv)
        for i, si in enumerate(s):
            if si >= 1.0:
                f[i] = p * si ** p * self.E   # limit s->1^-: |{M>s}| -> |E|
            else:
                f[i] = p * si ** p * self.level_measures(si)['M']
        h = v[1] - v[0]
        simpson = h / 3 * (f[0] + f[-1] + 4 * f[1:-1:2].sum() + 2 * f[2:-1:2].sum())
        return part0 + simpson
