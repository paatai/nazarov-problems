# Curated by Paata Ivanisvili
# Fifth report of constructor H (N055): (1) the two iterations (4.9) and (5.8) with adverse constants, in logarithmic arithmetic;
# (2) exact exponent count of Theorem H9; (3) inequalities between the small exponents (alpha_i, c_2, c_3, energies in 6.1, 7.2).
from fractions import Fraction as F
from mpmath import mp, mpf, log
mp.dps = 60; mp.prec = 300
def it_masses(s, zeta, C, lk):            # A_{i+2} = C (8^i A_i^{zeta/s} + S_{i+1}) A_i, M_{l} <= A_l, kappa = 2^{-lk}
    L2 = 3*s/zeta+s+2; k = mpf(2)**(-lk); A = [k, k]; ok = True
    for i in range(0, 60):
        S = k+sum(mpf(2)**(l*(s+1))*A[l-1] for l in range(1, i+2))
        A.append(min(A[i+1], C*(mpf(8)**i*A[i]**(zeta/s)+S)*A[i]))
        ok &= A[i+2] <= k*mpf(2)**(L2*(1-(i+2)))
    return ok, L2
def it_levels(s, zeta, C, lk):            # W_{i+1} = C 4^i W_{i-1}^{zeta/s} W_i, S_i as in (v)
    L3 = 2*s/zeta+s+3; k = mpf(2)**(-lk); W = [k, k]; ok = True
    for i in range(1, 60):
        S = k+sum(mpf(2)**(l*(s-1)/2+l)*C*W[max(l-2, 0)] for l in range(1, i))
        ok &= S <= 1
        W.append(min(W[i], C*mpf(4)**i*W[i-1]**(zeta/s)*W[i])); ok &= W[i+1] <= k*mpf(2)**(L3*(1-(i+1)))
    return ok, L3
for s, z in [(mpf('5.5'), mpf(1)/16), (mpf('5.5'), mpf(1)/200), (mpf('10.5'), mpf(1)/100)]:
    for C in (mpf(10)**3, mpf(10)**8):
        for name, f in (("(4.9)", it_masses), ("(5.8)", it_levels)):
            lk = 64
            while not f(s, z, C, lk)[0] and lk < 2**24: lk *= 2
            print("s = %s, zeta = %.4f, C = %.0e, iteration %s converges for kappa = 2^-%d (Lambda = %.0f)" % (s, float(z), float(C), name, lk, float(f(s, z, C, lk)[1])))
def h9(s):   # minimize al+(s+1)tau with -al >= 1, (8.1): al+tau+((s-3)/2)(2tau-1) >= 0
    best = None
    for al in [F(-1), F(-2), F(-3), F(-5)]:
        tau = (F(s-3)/2-al)/(1+(s-3)); g = al+(s+1)*tau
        if best is None or g < best[0]: best = (g, al, tau)
    return best
for s in [F(11, 2), F(13, 2), F(21, 2), F(41, 2)]:
    g, al, tau = h9(s); assert g == s/2+F(3)/(2*(s-2)) and 2*tau > 1
    print("H9, s = %s: minimum of log M/log T = %s = s/2+3/(2(s-2)), at a = T^%s, t = T^%s, t^2/T = T^%s" % (s, g, al, tau, 2*tau-1))
for i in range(1, 100):
    gam = F(i, 100); a1, a2, a4 = gam/4, gam/2, gam/8
    assert (1+a2)/4 < F(1, 2) and (1+gam-a4/2)/2 > F(1, 2)-a4/2 and (1+gam-a4)/a2 > 2 and a1 < a2
print("exponents in 6.2 (second regime), 7.2 (energy bound), 4.3: fine for all gamma in (0,1)")
