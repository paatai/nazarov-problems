# Curated by Paata Ivanisvili
# RIGOROUS check (ball arithmetic) of the maximum condition for nu_1 = theta (2 pi)^{-j/2} sum_{|S|=j} 1_{I^S} dH^j on all coordinate j-planes of R^k, theta = 1/(C(k,j) g0^j), via Lemma O:
# (z+t^{1/2}N)^2/t is a Poisson(z^2/2t) mixture of chi^2_{2i+1}; with u_i=e^{-z_i^2/2t}: P_t 1_I(z_i) <= u_i G+(1-u_i)R, G=P(a^2<=t chi^2_1<=b^2), R=sup_{i>=1}P(a^2<=t chi^2_{2i+1}<=b^2)
# => Theta_1(z,t) <= max_{0<=m<=j} theta C(k-m,j-m) R^m G^{j-m}.  m=0: <=1 because G<=g0; m=j: theta<=1; t>=1: R<=g0 (r_1 decreases for t>=1/3, r_1(1)=g0; r_i<=P(chi^2_5<=b^2), i>=2).  Rest: 1<=m<=j-1, 0<t<=1.
import sys
from math import comb
from rigorous_trace import *
from rational_q import FAM, qof
def F(i, x):                                                             # cdf of chi^2_{2i+1}
    s = 0; c = arb(1)
    for l in range(1, i + 1): c = c / (2 * l - 1); s = s + c * x ** (l - 1) * x.sqrt()
    return (x / 2).sqrt().erf() - (2 / arb.pi()).sqrt() * (-x / 2).exp() * s
def check(j, k, N, q, step=Fraction(1, 200), tmin=Fraction(1, 200)):
    e = Ex(j, comb(k, j), N, q); a2, b2 = e.a ** 2, e.b ** 2; ok = bool(e.th <= 1) and bool(F(2, b2) < e.g0)
    G = lambda t: F(0, b2 / t) - F(0, a2 / t); worst = 0; t2 = Fraction(1); n = 0
    while t2 > tmin:
        t1 = t2 * (1 - step); T1, T2 = Q(t1), Q(t2); g = G(T2); R = [F(i, b2 / T1) - F(i, a2 / T2) for i in range(1, 6)] + [F(6, b2 / T1)]
        for m in range(1, j):
            v = max(float((e.th * comb(k - m, j - m) * r ** m * g ** (j - m)).upper()) for r in R); worst = max(worst, v)
        t2 = t1; n += 1
        if t2.denominator > 10 ** 40: t2 = Fraction(int(t2 * 10 ** 12) + 1, 10 ** 12)                 # rounded UP: the intervals overlap
    small = max([float((e.th * comb(k - m, j - m) * G(Q(t2))).upper()) for m in range(1, j)] + [0.])
    return ok, worst, small, n, e
if __name__ == "__main__":
    for key in (sys.argv[1:] or FAM):
        j, k, N = FAM[key]; q = qof(j, k); ok, w, sm, n, e = check(j, k, N, q)
        print(f"{key}: all coordinate {j}-planes of R^{k}, q={q}, a={float(e.a):.6f}, b={float(e.b):.6f}, g0={float(e.g0):.6f}, theta={float(e.th):.7f}; side conditions {ok}; sup over (0,1], 1<=m<=j-1: {w:.5f} on {n} intervals, below the last one {sm:.2e};  MAXIMUM CONDITION PROVED: {ok and w < 1 and sm < 1}", flush=True)
