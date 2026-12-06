"""Checks of Propositions 4.2 and 4.3: hypotheses (i)-(iii) of Theorem 1.3 for M_p.

For each p and sample points (x, y) (x = 1 by homogeneity):
  * gradient and Hessian of M_p by central finite differences, computed directly
    from M_p(x,y) = x^p F_k(y/x) (numerical inversion of t(z));
  * comparison with the dual formulas  grad M = (P, -s),
    Hess M = (det J)^{-1} [[U_ss, U_Ps], [U_Ps, U_PP]]  at (P,s) = Psi^{-1}(x,y);
  * eigenvalues of A = [[M_xx + M_y/y, M_xy], [M_xy, M_yy]]  (expect one negative
    eigenvalue and one eigenvalue that is zero up to the finite-difference error);
  * sign of M_y;
  * convexity of tau -> M_p(1, sqrt(tau)) (second differences on a grid) and
    monotonicity of s/y in y, which is the content of (iii).
"""
import mpmath as mp
from bc_lib import Mp

mp.mp.dps = 50
out = print

PS = ['1.02', '1.05', '1.1', '1.2', '1.3', '1.4', '1.5', '1.6', '1.75', '1.9', '1.98']
YS = ['1e-3', '0.05', '0.3', '1', '3', '20', '1e3']
h = mp.mpf(10) ** -12

out("p = exponent; for x = 1 and y in %s:" % YS)
out("  dgrad = max rel. difference of FD gradient and (P,-s)")
out("  dhess = max rel. difference of FD Hessian and dual formula")
out("  lam_min = max over points of (smallest eigenvalue of A)/|A|   (negative)")
out("  lam_ratio = max over points of |largest eigenvalue|/|smallest eigenvalue| (FD, ~0)")
out("  My_max = max over points of M_y/|M|                             (negative)")
out("%6s %10s %10s %11s %11s %11s" % ('p', 'dgrad', 'dhess', 'lam_min', 'lam_ratio', 'My_max'))
for p in PS:
    m = Mp(mp.mpf(p))
    dg = dh = mp.mpf(0)
    lmin = -mp.inf
    lrat = mp.mpf(0)
    mymax = -mp.inf
    for ys in YS:
        x, y = mp.mpf(1), mp.mpf(ys)
        hy = h * y                               # relative step in y
        M = m.M
        f0 = M(x, y)
        fxp, fxm = M(x + h, y), M(x - h, y)
        fyp, fym = M(x, y + hy), M(x, y - hy)
        fpp, fpm = M(x + h, y + hy), M(x + h, y - hy)
        fmp, fmm = M(x - h, y + hy), M(x - h, y - hy)
        Mx = (fxp - fxm) / (2 * h)
        My = (fyp - fym) / (2 * hy)
        Mxx = (fxp - 2 * f0 + fxm) / h ** 2
        Myy = (fyp - 2 * f0 + fym) / hy ** 2
        Mxy = (fpp - fpm - fmp + fmm) / (4 * h * hy)
        P, s = m.dual_of(x, y)
        Upp, Ups, Uss, detJ = m.dual_hessian_data(P, s)
        H_dual = [Uss / detJ, Ups / detJ, Upp / detJ]
        dg = max(dg, abs(Mx - P) / (abs(P) + s), abs(My + s) / (abs(P) + s))
        sc = max(abs(v) for v in H_dual)
        dh = max(dh, max(abs(a - b) for a, b in zip([Mxx, Mxy, Myy], H_dual)) / sc)
        A = mp.matrix([[Mxx + My / y, Mxy], [Mxy, Myy]])
        ev = sorted(mp.eigsy(A)[0])
        nrm = max(abs(ev[0]), abs(ev[1]))
        lmin = max(lmin, ev[0] / nrm)
        lrat = max(lrat, abs(ev[1]) / abs(ev[0]))
        mymax = max(mymax, My / abs(f0))
    out("%6s %10s %10s %11s %11s %11s" % (p, mp.nstr(dg, 3), mp.nstr(dh, 3), mp.nstr(lmin, 4),
                                       mp.nstr(lrat, 3), mp.nstr(mymax, 4)))

out("\n(iii) convexity of g(tau) = M_p(1, sqrt(tau)):")
out("  d2min = min over tau in a geometric grid [1e-6, 1e4] (121 points) of")
out("          (g(tau(1+e)) - 2 g(tau) + g(tau(1-e))) / (e^2 tau^2 |g'(tau)| / tau), e = 1e-6")
out("  mono  = min over the grid of the increments of -s/y = 2 g'(tau)  (must be >= 0)")
out("%6s %12s %12s" % ('p', 'd2min', 'mono'))
for p in PS:
    m = Mp(mp.mpf(p))
    d2min = mp.inf
    mono = mp.inf
    prev = None
    e = mp.mpf(10) ** -6
    for j in range(121):
        tau = mp.mpf(10) ** (-6 + mp.mpf(j) / 12)
        g = lambda u: m.M(1, mp.sqrt(u))
        g0, gp, gm = g(tau), g(tau * (1 + e)), g(tau * (1 - e))
        P, s = m.dual_of(1, mp.sqrt(tau))
        gprime = -s / (2 * mp.sqrt(tau))
        d2 = (gp - 2 * g0 + gm) / (e * e * tau * tau) / (abs(gprime) / tau)
        d2min = min(d2min, d2)
        if prev is not None:
            mono = min(mono, 2 * gprime - prev)
        prev = 2 * gprime
    out("%6s %12s %12s" % (p, mp.nstr(d2min, 4), mp.nstr(mono, 4)))
