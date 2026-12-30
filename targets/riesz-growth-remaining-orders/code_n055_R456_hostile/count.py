# Curated by Paata Ivanisvili
# The count of R6, Section 5, and of H4, Section 7, as linear programs in logarithmic variables (base T):  a = T^-al, t = T^tau, lam = T^-l, t2 = T^tau2.
import numpy as np
from scipy.optimize import linprog
def regD(s):   # unknowns g, tau, al.  g = (s+1)tau - al; al >= 1; 0 <= tau <= 1; tau3 = ((s+1)tau+1)/(s+2); 3 tau3 - al - 1 + (s-5)/2 max(2tau-1, 0) >= 0
    out = []
    for low in (0, 1):   # rho_0 >= 1 (tau >= 1/2) or rho_0 < 1
        c = (s-5)/2 if low == 0 else 0
        r = linprog([1, 0, 0], A_ub=[[0, -(3*(s+1)/(s+2)+2*c), 1]], b_ub=[3/(s+2)-1-c], A_eq=[[1, -(s+1), 1]], b_eq=[0], bounds=[(None, None), (.5, 1) if low == 0 else (0, .5), (1, None)])
        out.append(r.fun if r.status == 0 else None)
    return out
def regF(s, rate=0.):  # unknowns g, tau, al, l, tau2.  (s+1)tau2 = (s+1)tau + l; l <= 1 - tau2; D(h2) <= varpi t2 (t2/h2)^rate, h2 = t2^2/(lam T); then rate 1 to rho_0 = t^2/T, then (s-3)/2
    # at2^3/T * (t2/h2)^rate * rho_0^{(s-5)/2} >= 1:  3 tau2 - al - 1 + rate (1 - l - tau2) + (s-5)/2 (2 tau - 1) >= 0   (rho_0 >= 1)
    c = (s-5)/2
    r = linprog([1, 0, 0, 0, 0], A_ub=[[0, -2*c, 1, rate, -3+rate], [0, 0, 0, 1, 1]], b_ub=[-1+rate-c, 1], A_eq=[[1, -(s+1), 1, 0, 0], [0, -(s+1), 0, -1, s+1]], b_eq=[0, 0], bounds=[(None, None), (.5, 1), (1, None), (0, None), (0, 1)])
    return r.fun if r.status == 0 else None
for s in (5, 6, 7, 8, 10, 20):
    d = regD(s); print('s = %2d: regime D: rho_0 >= 1: %.6f, rho_0 < 1: %s; regime F, rate 0: %.6f, rate 3/(s+2): %.6f, rate 0.6: %.6f;  s/2+3/(s^2-7) = %.6f, 2(s-1)/3 = %.4f, s/2 = %.1f' % (s, d[0], 'infeasible' if d[1] is None else '%.6f' % d[1], regF(s), regF(s, 3/(s+2)), regF(s, .6), s/2+3/(s*s-7), 2*(s-1)/3, s/2))
print('How much of (NG) is needed?  Regime F with inward rate A on [h_2,t_2] (A = 0: (NG); A = 1: what [R5, Lemma 2] gives without H4):')
for s in (6, 7, 8, 10, 20):
    lo, hi = 0., 1.
    for _ in range(50):
        mid = (lo+hi)/2; lo, hi = (mid, hi) if regF(s, mid) > s/2 else (lo, mid)
    print('s = %2d: exponent for A = 1: %.4f (s/2 = %.1f); exponent > s/2 iff A < %.4f;  3/(s+2) = %.4f, 3/s = %.4f' % (s, regF(s, 1.), s/2, lo, 3/(s+2), 3/s))
s = 6; t = (s*s+s-8)/(2*(s*s-7)); print('extremal case s = 6: a = 1/T, t = T^%.4f, t_3 = T^%.4f, rho_0 = t^2/T = T^%.4f, M = T^%.4f' % (t, ((s+1)*t+1)/(s+2), 2*t-1, (s+1)*t-1))
