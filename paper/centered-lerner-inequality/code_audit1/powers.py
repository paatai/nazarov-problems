"""Check of the optional shorter proof of Theorem 2 (report, Section 9).

c_a = sup_r A_r|.|^{-a}(e), |e| = 1, for balls in R^n and n-2 <= a < n-1.  Claim: c_a - 1 <= C(n)(a-n+2),
so f_a = min(1,|x|^{-a}) satisfies ||M f_a - f_a||_p <= C(n)(a-n+2)||f_a||_p whenever ap > n.
Printed: (c_a - 1)/(a-n+2), which must stay bounded as a -> n-2.
Run: nice -n 10 python3 powers.py
"""
import numpy as np
from scipy.special import gammaln, roots_legendre


def panels(a, b, sing, m=14):
    """Gauss-Legendre nodes on [a,b], graded geometrically towards the point sing (an end point)"""
    L = b - a
    e = np.concatenate([[0.0], L * 2.0 ** np.arange(-m, 1)])
    x0, w0 = roots_legendre(40)
    xs, ws = [], []
    for u, v in zip(e[:-1], e[1:]):
        xs.append((u + v) / 2 + (v - u) / 2 * x0); ws.append((v - u) / 2 * w0)
    x, w = np.concatenate(xs), np.concatenate(ws)
    return (a + x if sing == a else b - x), w


def sphere_mean(n, a, s):
    """mean of |y|^{-a} over {|y-e| = s}: average of (1+s^2-2 s cos th)^{-a/2} with density c sin^{n-2} th"""
    th, w = panels(0.0, np.pi, 0.0, 30)
    c = np.exp(gammaln(n / 2) - gammaln((n - 1) / 2)) / np.sqrt(np.pi)
    q = (1 - s) ** 2 + 4 * s * np.sin(th / 2) ** 2
    return c * np.sum(w * np.sin(th) ** (n - 2) * q ** (-a / 2))


for n in (3, 4, 6):
    # check of Newton's theorem
    for s in (0.3, 0.9, 1.0, 1.7):
        assert abs(sphere_mean(n, n - 2, s) - min(1, s ** (2 - n))) < 1e-8
    row = []
    for h in (0.4, 0.2, 0.1, 0.05, 0.01, 0.001):
        a = n - 2 + h
        # A_r = n r^{-n} int_0^r s^{n-1} m_a(s) ds, computed separately for every r (panels graded towards s = 1)
        best = 0.0
        s1, w1 = panels(0.0, 1.0, 1.0, 20)
        I1 = np.sum(w1 * s1 ** (n - 1) * np.array([sphere_mean(n, a, t) for t in s1]))
        for r in (0.25, 0.5, 0.75, 0.9, 1.0, 1.02, 1.05, 1.1, 1.15, 1.2, 1.3, 1.5, 2.0):
            if r <= 1:
                sr, wr = panels(0.0, r, r, 12)
                I = np.sum(wr * sr ** (n - 1) * np.array([sphere_mean(n, a, t) for t in sr]))
            else:
                sr, wr = panels(1.0, r, 1.0, 14)
                I = I1 + np.sum(wr * sr ** (n - 1) * np.array([sphere_mean(n, a, t) for t in sr]))
            best = max(best, n * I / r ** n)
        ca = best
        row.append('a-n+2=%.3f: %.4f' % (h, (ca - 1) / h))
    print('n=%d  (c_a-1)/(a-n+2):  %s' % (n, '  '.join(row)))
