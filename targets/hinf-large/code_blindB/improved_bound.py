"""Improved bound ||g||_2^2 <= 3 ||f||_2^2 (Corollary J' of blind_reconstruction_B.md) and its sharpness within the method.

(1) Pointwise inequality  F(r) = 2 phi(r) + (4/pi^2) r^2 atan(r)^2 - r^2 >= 0  (proof in the md file: F(0)=0, F' >= 0).
    Here: interval-arithmetic check of F'(r)/2 = (a-r) + (4/pi^2) r a (a + r/(1+r^2)) > 0 on [1e-3, 50] (monotone pieces),
    plus the two analytic lower bounds used in the proof evaluated at the split point.
(2) LP: sup E[r^2] over distributions of r >= 0 with E[phi(r)] <= rho^2/2 and E[r^2 atan(r)^2] <= pi^2 rho^2/2
    (the two constraints used), compared with 3 rho^2; and K(rho) = (pi/2)(1/rho)(1 + 2 Y(rho)).
"""
import numpy as np
from mpmath import iv, mp
from scipy.optimize import linprog

iv.dps = 30


def Fprime_half_iv(r):
    r = iv.mpf(r)
    a = iv.atan2(r, iv.mpf(1))
    return (a - r) + 4 / iv.pi ** 2 * r * a * (a + r / (1 + r * r))


def check_Fprime():
    # F'/2 on a grid of small intervals: evaluate with interval arguments (crude but rigorous enclosure per cell)
    lo = mp.mpf('0.001')
    worst = None
    # cells of relative width 1e-4 on [0.05, 50]; near 0 the crude cell enclosure cannot resolve F'/2 ~ 0.47 r^3
    # (dependency effect), and the analytic proof in the md file is what covers all r > 0.
    edges = list(np.geomspace(0.05, 50, 70000))
    for x0, x1 in zip(edges[:-1], edges[1:]):
        X = iv.mpf([x0, x1])
        a = iv.atan2(X, iv.mpf(1))
        val = (a - X) + 4 / iv.pi ** 2 * X * a * (a + X / (1 + X * X))
        if worst is None or val.a < worst[0]:
            worst = (val.a, x0, x1)
    return worst


def phi(r):
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def lp_sup(rho, rmax=1e5, n=6000):
    r = np.concatenate([[0.0], np.geomspace(1e-4, rmax, n)])
    c = -(r ** 2)
    A_ub = np.vstack([phi(r), r ** 2 * np.arctan(r) ** 2])
    b_ub = np.array([rho ** 2 / 2, np.pi ** 2 * rho ** 2 / 2])
    A_eq = np.ones((1, r.size))
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=(0, None), method='highs')
    p = res.x
    supp = [(r[i], p[i]) for i in np.argsort(-p)[:4] if p[i] > 1e-9]
    return -res.fun, supp


def main():
    w = check_Fprime()
    print('min of interval enclosure of F\'(r)/2 over [0.05, 50]: %s on cell [%.4f, %.4f]' % (w[0], w[1], w[2]))
    # analytic pieces of the proof
    q = mp.sqrt(1 + mp.mpf('1.43') ** 2)
    print('split r0 = 1.43: q =', mp.nstr(q, 8), '<= 1/(pi/2-1) =', mp.nstr(1 / (mp.pi / 2 - 1), 8))
    d = 1 / mp.mpf('1.43')
    G = mp.pi / 2 - 2 / mp.pi * (1 + d ** 2 / (1 + d ** 2)) - d
    print('G(1/1.43) =', mp.nstr(G, 8), '(> 0 needed)')
    # LP comparison
    for rho in [0.25, 1 / np.sqrt(6), 0.5, 0.75, 1.0]:
        Y, supp = lp_sup(rho)
        K_lp = np.pi / 2 / rho * (1 + 2 * Y)
        K_3 = np.pi / 2 / rho * (1 + 6 * rho ** 2)
        print('rho=%.4f  LP sup E|g|^2 = %.5f  (3 rho^2 = %.5f, ratio %.3f)   K_LP=%.4f  K_3rho2=%.4f  support=%s'
              % (rho, Y, 3 * rho ** 2, Y / (3 * rho ** 2), K_lp, K_3, [(round(a, 3), round(b, 5)) for a, b in supp]))
    # optimise K over rho with the LP value
    best = min((np.pi / 2 / rho * (1 + 2 * lp_sup(rho)[0]), rho) for rho in np.linspace(0.3, 0.6, 31))
    print('best K with LP value of the two constraints: %.4f at rho = %.3f ; pi*sqrt(6) = %.4f' % (best[0], best[1], np.pi * np.sqrt(6)))


if __name__ == '__main__':
    main()
