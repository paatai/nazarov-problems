"""Numerical checks of the density lemmas D1, D2 and of the pointwise lemma (constructor_A.md, II.7):
  D1: |E cap I| <= psi(|I|) for every interval I;
  D2: |E cap [0,w]| >= (m+1)/(m+2) psi(w) for 0 <= w <= L_K;
  P : T 1_E <= (1 + eta_m) M 1_E on conv(E), 1 + eta_m = (1 + 2/m)(1 + 1/(2m))^(3 + log2 m).
psi = concave piecewise-linear interpolant of (0,0), (L_i, 2^i), with psi(l) = l on [0,1]."""
import numpy as np
from hier import hier_set
from trap import T_at


def make_psi(m, imax):
    L = (2 + 1.0 / m) ** np.arange(imax + 1)
    xs = np.concatenate([[0.0], L])
    ys = np.concatenate([[0.0], 2.0 ** np.arange(imax + 1)])
    return lambda l: np.interp(l, xs, ys)


def mass_left_of(a, b, y):
    """G(y) = |E cap (-inf, y]| for E = union [a_k, b_k] (sorted, disjoint)."""
    w = b - a
    cw = np.concatenate([[0.0], np.cumsum(w)])
    k = np.searchsorted(a, y, side='right') - 1
    out = np.zeros_like(y)
    ok = k >= 0
    kk = k[ok]
    out[ok] = cw[kk] + np.minimum(y[ok] - a[kk], w[kk])
    return out


def check_D1_D2(m, K, nl=4000):
    a, b = hier_set(m, K)
    psi = make_psi(m, K + 3)
    LK = b[-1]
    worst1 = 0.0
    for l in np.concatenate([np.exp(np.linspace(np.log(1e-3), np.log(1.2 * LK), nl)),
                             (2 + 1.0 / m) ** np.arange(K + 1),
                             (2 + 1.0 / m) ** np.arange(K) * (1 + 1.0 / m)]):
        left = np.concatenate([a, b - l])          # an optimal interval has an endpoint at an endpoint of E
        mass = mass_left_of(a, b, left + l) - mass_left_of(a, b, left)
        worst1 = max(worst1, mass.max() / psi(l))
    w = np.concatenate([np.linspace(1e-6, LK, 200001), a, b])
    w = w[(w > 0) & (w <= LK)]
    ratio2 = mass_left_of(a, b, w) / psi(w)
    return worst1, ratio2.min(), (m + 1.0) / (m + 2.0)


if __name__ == '__main__':
    print('D1: max |E cap I|/psi(|I|) (claim <= 1);  D2: min phi/psi (claim >= (m+1)/(m+2))')
    for (m, K) in [(1, 10), (2, 10), (4, 10), (9, 10), (16, 10), (64, 9)]:
        w1, w2, rp = check_D1_D2(m, K)
        print('  m=%3d K=%2d   D1 max = %.6f   D2 min = %.6f   (m+1)/(m+2) = %.6f' % (m, K, w1, w2, rp))
    rng = np.random.default_rng(3)
    print('P: max T/M over random gap points vs 1 + eta_m')
    for (m, K) in [(2, 6), (4, 6), (16, 5)]:
        a, b = hier_set(m, K)
        lo, hi = b[:-1], a[1:]
        idx = rng.integers(0, len(lo), 60)
        us = lo[idx] + rng.uniform(0.02, 0.98, 60) * (hi[idx] - lo[idx])
        q = max(T_at(a, b, u)[0] / T_at(a, b, u)[1] for u in us)
        print('  m=%3d K=%d   max T/M = %.4f   1+eta_m = %.4f'
              % (m, K, q, (1 + 2.0 / m) * (1 + 0.5 / m) ** (3 + np.log2(m))))
