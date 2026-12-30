# Curated by Paata Ivanisvili
"""Own check of (5.4) and (5.8) of Theorem 5 for single dimensions d (interval arithmetic mpmath.iv; the search for the points alpha is in floating point).
With s=sin(alpha/2) resp. sin(alpha), B_m(s)=P(u_1>s) (u uniform on S^{m-1}), T_m(alpha)=c_m sin^{m-1}(alpha)/(m-1)-cos(alpha)B_m(cos alpha):
  E_m(alpha)=(1+cos alpha)(1-B_m(sin(alpha/2)))+T_m(alpha),  E'_m(alpha)=cos(alpha)(1-B_m(sin alpha))+T_m(alpha),
  zeta_m(alpha)=c_m cos^{m-1}(alpha/2)(m/(m-1)-sin(alpha/2))-B_m(sin(alpha/2)),  Z_m=m c_m cos^{m-1}(alpha)/(m-1),
  B_m(s)=B_{m-2}(s)-c_m s(1-s^2)^{(m-3)/2}/(m-2), B_2=arccos(s)/pi, B_3=(1-s)/2, c_m=c_{m-2}(m-2)/(m-3), c_2=1/pi, c_3=1/2.   (The program under test integrates sin^{m-2} without normalisation.)
Normal tail: Mills' ratio between two consecutive convergents of 1/(x+1/(x+2/(x+3/(x+...)))).   Usage: python3 t5_own.py d1 d2 ... """
import sys, numpy as np
from mpmath import iv, mp, mpf
from scipy.special import betainc, gammaln
from scipy.optimize import brentq
iv.prec = 170; mp.prec = 170; I = iv.mpf; PI = iv.pi; lo = lambda x: mpf(x.a); hi = lambda x: mpf(x.b)
def cB(m, s):                                                                        # (c_m, B_m(s)) for an interval s in (0,1)
    if m % 2: c, B, k, w = I(1)/2, (1-s)/2, 3, I(1)
    else: c, B, k, w = 1/PI, acos(s)/PI, 2, 1/iv.sqrt(1-s*s)
    r = 1-s*s
    while k < m: k += 2; c = c*(k-2)/(k-3); w = w*r; B = B-c*s*w/(k-2)                # w=(1-s^2)^{(k-3)/2}
    return c, B
def acos(s):                                                                         # arccos of an interval in (0,1) from floating point values, verified with iv.cos
    a, b = mp.acos(hi(s))-mpf(10)**-40, mp.acos(lo(s))+mpf(10)**-40; assert lo(iv.cos(I(a))) >= hi(s) and hi(iv.cos(I(b))) <= lo(s); return I([a, b])
def Tm(m, a): c, B = cB(m, iv.cos(a)); return c*iv.sin(a)**(m-1)/(m-1)-iv.cos(a)*B
def E(m, a, kind): s = iv.sin(a/2) if kind == "R" else iv.sin(a); c, B = cB(m, s); return ((1+iv.cos(a)) if kind == "R" else iv.cos(a))*(1-B)+Tm(m, a)
def dE(m, a, kind):                                                                  # derivative: c cos^m(a/2)-sin a P(a), P = 1-B(sin(a/2))-B(cos a);  c cos^{m-1}a-sin a P', P' = 1-B(sin a)-B(cos a)
    s = iv.sin(a/2) if kind == "R" else iv.sin(a); c, B = cB(m, s); B2 = cB(m, iv.cos(a))[1]; return (c*iv.cos(a/2)**m if kind == "R" else c*iv.cos(a)**(m-1))-iv.sin(a)*(1-B-B2)
def zeta(m, a, kind):
    c, B = cB(m, iv.sin(a/2)); return c*iv.cos(a/2)**(m-1)*(I(m)/(m-1)-iv.sin(a/2))-B if kind == "R" else m*c*iv.cos(a)**(m-1)/(m-1)
# floating point versions for the search
cf = lambda m: np.exp(gammaln(m/2)-gammaln((m-1)/2))/np.sqrt(np.pi); Bf = lambda m, s: .5*betainc((m-1)/2, .5, 1-s*s)
def Ef(m, a, k): return ((1+np.cos(a))*(1-Bf(m, np.sin(a/2))) if k == "R" else np.cos(a)*(1-Bf(m, np.sin(a))))+cf(m)*np.sin(a)**(m-1)/(m-1)-np.cos(a)*Bf(m, np.cos(a))
def dEf(m, a, k): return (cf(m)*np.cos(a/2)**m if k == "R" else cf(m)*np.cos(a)**(m-1))-np.sin(a)*(1-Bf(m, np.sin(a/2) if k == "R" else np.sin(a))-Bf(m, np.cos(a)))
def zf(m, a, k): return cf(m)*np.cos(a/2)**(m-1)*(m/(m-1)-np.sin(a/2))-Bf(m, np.sin(a/2)) if k == "R" else m*cf(m)*np.cos(a)**(m-1)/(m-1)
def top(m, k):                                                                       # float maximum point; interval bounds lo <= E_m <= up; unimodality verified
    x = brentq(lambda a: dEf(m, a, k), 1e-3, .95 if k == "R" else .75, xtol=1e-13); a, b = I(x-1e-9), I(x+1e-9); assert lo(dE(m, a, k)) > 0 > hi(dE(m, b, k))
    # E' / sin a = F - P with F decreasing; P increases up to the point A with 2 sin(A/2) = 2^{-1/(m-2)} (R) resp. A = pi/4 (diam), then decreases
    if k == "R":
        A = 2*mp.asin(mpf(2)**(-mpf(1)/(m-2))/2); assert x+1e-9 < A; F = lambda t: cB(m, iv.sin(t/2))[0]*iv.cos(t/2)**m/iv.sin(t); P = lambda t: 1-cB(m, iv.sin(t/2))[1]-(cB(m, iv.cos(t))[1] if lo(iv.cos(t)) > 0 else I("0.5"))
        g = [mpf(x+1e-9), A, (A+mp.pi/2)/2, mp.pi/2-mpf(10)**-30]; assert lo(P(I(A)))>hi(F(I(A)))                                                           # on [x,A]: F decreasing, P increasing
        assert all(lo(P(I(v))) > hi(F(I(u))) for u, v in zip(g[1:], g[2:]))                                                                                 # on [A,pi/2]: P >= P(right end), F <= F(left end)
    else: assert x < mp.pi/6-1e-6 and hi(cB(m, I("0.5"))[0]*I(2)**(-I(m-1)/2)*iv.sqrt(I(2))) < .5
    v = E(m, I(x), k); return x, lo(v), hi(v)+mpf(2)*mpf(10)**-9                         # |E'| <= 1 because c_m cos^m <= c_m cos^m(a/2) = sin(a)P <= 1 near the maximum
def mills(x):                                                                        # lower bound of Q(x)/phi(x), x > 0
    def conv(n):
        t = x
        for j in range(n, 0, -1): t = x+j/t
        return 1/t
    return I(min(lo(conv(120)), lo(conv(121))))
def mom(N):                                                                          # upper bounds: kappa, E max|w|^p for p = 1..4
    ph = lambda x: iv.exp(-x*x/2)/iv.sqrt(2*PI); best = [mpf(99)]*5
    for x0 in np.linspace(1., 5.2, 85):
        x = I(float(x0)); f, r = ph(x), mills(x); v = [x+N*f*(1-x*r), x+2*N*f*(1-x*r)]
        if x0 > 1: v += [x**2+2*N*f*(x-(x**2-1)*r)]
        else: v += [I(99)]
        v += [x**3+2*N*f*(x**2+2-x**3*r), x**4+2*N*f*(x**3+3*x-(x**4-3)*r) if x0 > 1.32 else I(999)]
        best = [min(p, hi(q)) for p, q in zip(best, v)] if x0 > 1. else best
    return [I(b) for b in best]
s2 = iv.sqrt(2*PI)
def cond54(d, k):
    m = d-1; x, El, Eu = top(m, k); _, _, E2 = top(d, k); De = I(E2)-I(El); dl = De/I(El); kap, _, M2, _, _ = mom(d+1); best = None
    c = []
    for h in np.linspace(.01, .3, 59):
        z = zf(m, x+h, k); gap = float(El)-Ef(m, x+h, k)
        if (gap >= z*float(hi(De)) if k == "R" else (1-float(hi(De)))*gap >= z*float(hi(De))): c.append((z, x+h))
    for z_, a in sorted(c)[::-1][:3]:
        A = I(a); z = zeta(m, A, k); gap = I(El)-E(m, A, k); ok = lo(gap-z*De) >= 0 if k == "R" else lo((1-De)*gap-z*De) >= 0
        if not ok: continue
        g = 1+z if k == "R" else I(El)+z; g = I(lo(g)); th = iv.sqrt(2*g*dl); v = lo(g-(kap/s2+th+dl*(I("1.5")+M2+g*(dl+th)))); best = v if best is None or v > best else best
    return best, De, El
def cond58(d, k, c0="0.02"):
    m, N = d-1, d+1; c0 = I(c0); x, El, Eu = top(m, k); _, _, E2 = top(d, k); De = I(E2)-I(El); e = I(El); dl = De/e; assert hi(dl) < lo(c0) and x*1.5 < 1.5; kap, K2, M2, M3, M4 = mom(N); p2 = 1-c0*c0; p = iv.sqrt(p2); q = lambda t: I(t)
    U = I(m+1)/(m-1)/s2*((kap+q("1.6")/e)/p2+q("2.3")/e); V = (kap/s2+c0/2+dl*(q("1.5")+M2))/p; eO = (d+2)*iv.sqrt(I(N))*iv.exp(-q("0.107")*m); best = None
    W = lambda A: iv.tan(A)*(1/(2*iv.sqrt(2*PI*m))+iv.sqrt(I(3)/m)/p2*(K2/2+q(".8")*c0+2*c0*(q(".8")*c0**2+c0*K2+q(".4")*M2)+4*c0**2*(q("1.6")*c0**3+M3))+eO)+(q(".8")/(m*s2)+I(3)/m/p**3*(q("1.5")*c0+q(".8")*K2+3*c0*(3*c0**2+M2)+3*c0**2*(6*c0**3+q("1.6")*M3)+8*c0**3*(3*c0**4+M4))+eO)/iv.cos(A)**2
    for f in (.72, .78, .84):
        for f2 in (1.2, 1.35):
            am, ap = I(x*f), I(x*f2); gam = min(lo(e-E(m, am, k)), lo(e-E(m, ap, k)))
            if gam <= 0: continue
            C = iv.cos(am/2)**(m-1) if k == "R" else iv.cos(am)**(m-1); L = 1-dl/c0-(U+V+q(".51")*(dl+c0))*De/I(gam); L = L*e if k == "D" else L; v = lo(L-(U*C+W(ap)+q(".51")*(dl+c0))); best = v if best is None or v > best else best
    return best, De, El
if __name__ == "__main__":
    for d in map(int, sys.argv[1:]):
        for k in "RD":
            out = []
            if d <= 105: v, De, El = cond54(d, k); out.append("(5.4) slack >= %s"%(mp.nstr(v, 4) if v is not None else "none"))
            if d >= 100: v, De, El = cond58(d, k); out.append("(5.8) slack >= %s"%(mp.nstr(v, 4) if v is not None else "none"))
            print("d=%d %s: E_(d-1) = %s, Delta <= %s ; %s"%(d, "R   " if k == "R" else "diam", mp.nstr(El, 9), mp.nstr(hi(De), 5), " ; ".join(out)), flush=True)
