# Curated by Paata Ivanisvili
"""Own check of the part d >= 1002 of Theorem 5 (m = d-1 >= 1001): the constants of items 1-4, and condition (5.8) for ALL real m in [1001, 10^12] (interval arithmetic, cells of relative length 1/200);
m >= 10^12: crude bounds at the end.  So for (5.8) no monotonicity in m is assumed (the text and thm5_tail.py evaluate only m = 1001 and use that all terms are monotone)."""
from mpmath import iv, mp, mpf
iv.prec = 80; mp.prec = 80; I = iv.mpf; PI = iv.pi; q = lambda t: I(t); lo = lambda x: mpf(x.a); hi = lambda x: mpf(x.b)
def items(m):                                                                        # the quotients that have to be <= 1.  Each of them DEcreases in m (1/m, L/m, 1/L and L^2/m decrease for m > e^2), so m = 1001 is enough
    L = iv.log(m); mill = iv.sqrt((m-1)/(m-3))/iv.sqrt(4*PI*L)                       # m*beta(alpha) <= mill for s^2 = 2L/(m-3)
    s2 = 2*L/(m-3); r = {}
    r["1  R: 2-E_m <= 4.05 L/m"] = hi((2*s2*m+2*mill)/L)/mpf("4.05")
    r["2  R: Delta <= 16.3 L/m^2"] = hi(q("16.2")*m/(m-1))/mpf("16.3")
    r["1  D: 1-E'_m <= 1.03 L/m"] = hi((s2/(1+iv.sqrt(1-s2))*m+mill)/L)/mpf("1.03")
    ca = 1-q("2.06")*L/m; r["2  D: Delta <= 4.2 L/m^2"] = hi(q("2.06")*(1+1/ca)*m/(m-1))/mpf("4.2")
    r["3  beta(alpha_-) >= .2547 m^(-1/4) L^(-1/2)  (inverse)"] = mpf("0.2547")/lo(iv.sqrt((m-q("1.5"))/(2*PI*m))*iv.exp(-2*L*L/m)*(1-m**q("-0.75"))/iv.sqrt(q(2)))
    r["moments: log(sqrt2 N+e) <= L+.36"] = hi(iv.log(iv.sqrt(q(2))*(m+2)+iv.e)-L)/mpf("0.36")
    return r
def cond(m, k):                                                                      # lower bound of left-right in (5.8)
    L = iv.log(m); L1 = L+q("0.36"); c0 = q("0.02"); p2 = 1-c0*c0; sq = iv.sqrt(2*PI); K2 = 2*iv.sqrt(L1); M2 = 4*L1; M3 = 8*L1*iv.sqrt(L1); M4 = 16*L1*L1; kap = iv.sqrt(2*iv.log(m+3)); eO = (m+3)*iv.sqrt(m+2)*iv.exp(-q("0.107")*m)
    be = q("0.2547")*m**q("-0.25")/iv.sqrt(L); C = iv.exp(-(m-1)*L/(4*m)); x = L/m
    if k == "R": eps, De, E, g1, g2, w = q("4.05")*x, q("16.3")*x/m, 2-q("4.05")*x, 2*be-q("4.05")*x, q("4.05")*x, q("16.2")*x
    else: eps, De, E, g1, g2, w = q("1.03")*x, q("4.2")*x/m, 1-q("1.03")*x, be-q("1.03")*x, q("1.03")*x, q("4.12")*x
    gam = I(min(lo(g1), lo(g2)))-mpf(10)**-90; assert lo(gam) > 0; dl = De/E; ca = 1-w; ta = iv.sqrt(2*w-w*w)/ca
    U = (m+1)/(m-1)/sq*((kap+q("1.6")/E)/p2+q("2.3")/E); V = (kap/sq+c0/2+dl*(q("1.5")+M2))/iv.sqrt(p2)
    W = ta*(1/(2*sq*iv.sqrt(m))+iv.sqrt(3/m)/p2*(K2/2+q(".8")*c0+2*c0*(q(".8")*c0**2+c0*K2+q(".4")*M2)+4*c0**2*(q("1.6")*c0**3+M3))+eO)+(q(".8")/(m*sq)+3/m/(p2*iv.sqrt(p2))*(q("1.5")*c0+q(".8")*K2+3*c0*(3*c0**2+M2)+3*c0**2*(6*c0**3+q("1.6")*M3)+8*c0**3*(3*c0**4+M4))+eO)/ca**2
    left = 1-dl/c0-(U+V+q(".51")*(dl+c0))*De/gam; left = left*E if k == "D" else left; return left-(U*C+W+q(".51")*(dl+c0)), left, U*C+W+q(".51")*(dl+c0)
worst = items(I(1001)); sl = {"R": (mpf(9), 0), "D": (mpf(9), 0)}; m = mpf(1001); n = 0
while m < mpf(10)**12:
    M = I([m, m*(1+mpf(1)/200)]); n += 1
    for k in "RD": v = lo(cond(M, k)[0]); sl[k] = min(sl[k], (v, m))
    m = m*(1+mpf(1)/200)
for a, b in worst.items(): print("%-62s quotient at m = 1001: %s"%(a, mp.nstr(b, 7)))
for k in "RD": print("%s: (5.8) on [1001,10^12], %d cells: left-right >= %s (cell at m = %s); at m = 1001: left >= %s, right <= %s"%(k, n, mp.nstr(sl[k][0], 4), mp.nstr(sl[k][1], 6), mp.nstr(lo(cond(I(1001), k)[1]), 4), mp.nstr(hi(cond(I(1001), k)[2]), 4)))
# m >= 10^12: L^2 <= m^(1/4) for L >= 27.6; so kappa <= 1.01 sqrt(2L), U <= .41(sqrt(2L)+4.1), U*C_- <= .42(sqrt(2L)+4.1) m^(-1/4) <= .005, W <= 1e-4, .51(delta+c0) <= .0103, Delta/gamma <= 5/m: left >= .98, right <= .02
L = mp.log(mpf(10)**12); print("m = 10^12: L^2/m^(1/4) = %s, .42(sqrt(2L)+4.1)m^(-1/4) = %s, "%(mp.nstr(L*L/1000, 4), mp.nstr(mpf(".42")*(mp.sqrt(2*L)+mpf("4.1"))/1000, 4)), {k: [mp.nstr(t, 4) for t in map(mp.mpf, (lo(cond(I(10)**12, k)[1]), hi(cond(I(10)**12, k)[2])))] for k in "RD"})
