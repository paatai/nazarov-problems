"""Sanity tests for trap.py: (i) rectangle averages of the diagonal set equal trapezoid
averages; (ii) no random trapezoid beats the computed T; (iii) single strip profile."""
import numpy as np
from trap import Local, T_at, M1d


def trap_avg(a, b, sig, lam, mu):
    """Exact average of 1_E against law(sig + lam U + mu V)."""
    L = Local(a, b, sig)          # local coords at the left end of the support
    return L.Q(np.array([lam]), np.array([mu]))[0]


def rect_avg_mc(a, b, x1, x2, y1, y2, rng, n=400000):
    X = rng.uniform(x1, x2, n)
    Y = rng.uniform(y1, y2, n)
    u = Y - X
    k = np.searchsorted(b, u)
    inside = (k < len(a)) & (u >= a[np.minimum(k, len(a) - 1)])
    return inside.mean()


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    a = np.array([0.0, 1.5, 4.0]); b = np.array([1.0, 2.0, 6.0])
    print('(i) rectangle average (Monte Carlo) vs trapezoid formula')
    for _ in range(4):
        x1 = rng.uniform(-3, 3); x2 = x1 + rng.uniform(0.1, 5)
        y1 = rng.uniform(-3, 3); y2 = y1 + rng.uniform(0.1, 5)
        # Y - X = (y1 - x2) + (x2-x1) U' + (y2-y1) V
        t = trap_avg(a, b, y1 - x2, x2 - x1, y2 - y1)
        print('  MC %.4f  formula %.4f' % (rect_avg_mc(a, b, x1, x2, y1, y2, rng), t))
    print('(ii) random trapezoids containing u never exceed computed T(u)')
    worst = -1
    for u in [-0.7, 1.2, 2.6, 3.3, 7.5]:
        T, m, kl, kr = T_at(a, b, u)
        for _ in range(20000):
            lam, mu = np.exp(rng.uniform(np.log(1e-3), np.log(30), 2))
            sig = u - rng.uniform(0, lam + mu)
            worst = max(worst, trap_avg(a, b, sig, lam, mu) - T)
        print('  u=%5.2f  T=%.6f  M=%.6f  Kl=%.6f  Kr=%.6f' % (u, T, m, kl, kr))
    print('  max(random trapezoid avg - T) = %.2e (should be <= ~0)' % worst)
    print('(iii) single interval [0,1]: T(-r) vs 1D M(-r)=1/(1+r)')
    a1 = np.array([0.0]); b1 = np.array([1.0])
    for r in [0.01, 0.1, 0.3, 0.5, 1.0, 2.0, 5.0, 20.0]:
        T, m, kl, kr = T_at(a1, b1, -r)
        print('  r=%6.2f  T=%.6f  M=%.6f  ratio=%.4f  (1+r)T=%.4f' % (r, T, m, T / m, (1 + r) * T))
