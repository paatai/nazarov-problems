# Curated by Paata Ivanisvili
"""Margin of several scalar inequalities, each of which would settle Problem 5 in R^3 (bodies without degree-2 part):
 M1 = [Cov(f,A)/(Ef EA) - Cov(f,1/h)/(Ef E(1/h))]/(Var f/(Ef)^2), f = rho^2   (ball limit (1/2+P_k(0)); >= 3/16)
 M2 = Cov(log rho, log(h A))/Var(log rho)                                   (ball limit 1+2P_k(0); >= 3/8)
 M3 = Cov(log h, log(h A))/Var(log h),  M4 = -Cov(log A, log(hA))/Var(log A)."""
import sys
import numpy as np
from scipy.optimize import minimize
from symbody import Sym
from search_p5 import random_convex


def margins(S, c):
    h, x, F, lam = S.geom(c)
    w = S.w
    r = np.linalg.norm(x, axis=1)
    J = w*h*F/r**3                         # weights for functions of the radial direction
    wd = x/r[:, None]
    a0, a, _ = S.section(c, -1., (h, x, F, lam))
    B = S.basis_at(wd)
    A_w = a0 + a @ B                       # A at the radial directions x/|x|
    # h at the radial directions: evaluate the expansion
    h_w = 1 + c @ B
    f = r**2
    E = lambda q: J @ q
    C = lambda p, q: E(p*q) - E(p)*E(q)
    M1 = (C(f, A_w)/(E(f)*E(A_w)) - C(f, 1/h_w)/(E(f)*E(1/h_w)))/(C(f, f)/E(f)**2)
    ph, ps, al = np.log(r), np.log(h_w), np.log(A_w)
    M2 = C(ph, ps + al)/C(ph, ph)
    A_u = a0 + a @ S.B
    e = lambda q: w @ q
    c2 = lambda p, q: e(p*q) - e(p)*e(q)
    hu, au = np.log(h), np.log(A_u)
    M3 = c2(hu, hu + au)/c2(hu, hu)
    M4 = -c2(au, hu + au)/c2(au, au)
    return M1, M2, M3, M4, lam.min()


if __name__ == '__main__':
    name, L, nt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    S = Sym(name, L, N=30)
    rng = np.random.default_rng(11)
    R = np.array([margins(S, random_convex(S, rng, decay=rng.uniform(.5, 4), frac=rng.uniform(.002, .4))) for _ in range(nt)])
    print(name, 'random bodies: minima of M1..M4', R[:, :4].min(0))
    for idx, lab in ((0, 'M1'), (1, 'M2')):
        best = None
        for t in range(4):
            c0 = random_convex(S, rng, decay=rng.uniform(1.5, 3), frac=.2)
            def fun(c):
                m = margins(S, c)
                return m[idx] + 50*max(0, .01 - m[4])**1
            res = minimize(fun, c0, method='Powell', options=dict(maxfev=2500, xtol=1e-4, ftol=1e-5))
            m = margins(S, res.x)
            if best is None or m[idx] < best[0]:
                best = (m[idx], m, res.x)
        print(name, 'minimized', lab, '%.4f' % best[0], 'all', np.round(best[1], 4), 'c', np.round(best[2][:6], 4))
