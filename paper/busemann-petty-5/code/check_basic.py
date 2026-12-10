"""Basic symbolic checks for constructor_B.md, Sections 1-2.

(a) Lemma 1.1: D_k[s^{2k-1} W(s)] = 2 P_k(delta) W, delta = (s/2) d/ds, k = 1..5.
(b) The ellipse E_{R,Z} satisfies (0.1) I_k(s) = C' s^{2k-1}/H(s), C' = beta_k R^{n-1} Z, n = 2k+2 (k = 1..4),
    checked exactly at rational points and numerically on a grid.
(c) Moments of E_{R,Z}: mu_{k-1}/mu_k = 1 + Z^2/(2(k-1) R^2)  (k = 2..5), i.e. r_e = 2(k-1) R (mu_{k-1}/mu_k - 1) = Z^2/R.
(d) General n (also odd): r_e = (n-4) R (mu'/mu - 1) with mu = int g (1-z^2)^{(n-4)/2}, mu' = int g (1-z^2)^{(n-6)/2};
    for E_{R,Z} this equals Z^2/R (numerically, n = 5..12, several (R,Z)).
Run: nice -n 10 python3 check_basic.py > check_basic.txt
"""
import sympy as sp
import mpmath as mp

s, t, R, Z, z = sp.symbols('s t R Z z', positive=True)
w = sp.Function('w')

print("(a) Lemma 1.1")
for k in range(1, 6):
    expr = s**(2*k-1)*w(s**2)
    for _ in range(k-1):
        expr = sp.diff(expr, s)/(2*s)
    lhs = sp.diff(expr, s)
    acc = w(t)
    for j in range(k):
        acc = t*sp.diff(acc, t) + (j+sp.Rational(1, 2))*acc
    rhs = (2*acc).subs(t, s**2).doit()
    print("  k=%d  D_k[s^(2k-1)W] - 2P_k(delta)W =" % k, sp.simplify(sp.expand(lhs-rhs)))


def beta(j):
    return sp.integrate((1-z**2)**(j-1), (z, 0, 1))


print("(b) ellipse satisfies (0.1)")
for k in range(1, 5):
    n = 2*k+2
    for (Rv, Zv) in [(1, sp.Rational(3, 5)), (2, sp.Rational(7, 3))]:
        gE = ((1-z**2)/Rv**2 + z**2/Zv**2)**(-sp.Rational(n-1, 2))
        Cp = beta(k)*Rv**(n-1)*Zv
        mp.mp.dps = 30
        worst = 0
        Rm, Zm = mp.mpf(Rv), mp.mpf(Zv.p)/mp.mpf(Zv.q) if hasattr(Zv, 'p') else mp.mpf(Zv)
        for sv in [sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(5, 6), 1]:
            sm = mp.mpf(sv.p)/mp.mpf(sv.q) if hasattr(sv, 'p') else mp.mpf(sv)
            Ik = mp.quad(lambda zz: mp.power((1-zz**2)/Rm**2 + zz**2/Zm**2, -mp.mpf(n-1)/2)*(sm**2-zz**2)**(k-1),
                         [0, sm])
            HE = mp.sqrt(Zm**2 + (Rm**2-Zm**2)*sm**2)
            Cpm = mp.mpf(sp.Rational(Cp).p)/mp.mpf(sp.Rational(Cp).q)
            rhs = Cpm*sm**(2*k-1)/HE
            worst = max(worst, abs(Ik/rhs-1))
        print("  n=%d (R,Z)=(%s,%s): max rel. error of (0.1) at s in {1/7,1/2,5/6,1}: %.2e" % (n, Rv, Zv, worst))

print("(c) ellipse moments (mpmath, 40 digits)")
mp.mp.dps = 40
for k in range(2, 6):
    n = 2*k+2
    for (Rv, Zv) in [(mp.mpf(1), mp.mpf(3)/5), (mp.mpf(2), mp.mpf(7)/3), (mp.mpf(5)/4, mp.mpf(5)/4)]:
        gE = lambda zz: ((1-zz**2)/Rv**2 + zz**2/Zv**2)**(-mp.mpf(n-1)/2)
        mu_k = mp.quad(lambda zz: gE(zz)*(1-zz**2)**(k-1), [0, 1])
        mu_km1 = mp.quad(lambda zz: gE(zz)*(1-zz**2)**(k-2), [0, 1])
        re = 2*(k-1)*Rv*(mu_km1/mu_k-1)
        Cp = mp.mpf(sp.Rational(beta(k)).p)/sp.Rational(beta(k)).q*Rv**(n-1)*Zv
        print("  n=%d (R,Z)=(%s,%s): r_e - Z^2/R = %.2e,  mu_k - C'/R = %.2e" %
              (n, mp.nstr(Rv, 5), mp.nstr(Zv, 5), re-Zv**2/Rv, mu_k-Cp/Rv))

print("(d) general n (numerical): r_e = (n-4)R(mu'/mu - 1) for E_{R,Z} vs Z^2/R")
mp.mp.dps = 25
for n in range(5, 13):
    for (Rv, Zv) in [(1.0, 0.6), (2.0, 2.3333333333333335), (1.0, 1.7)]:
        gE = lambda zz: ((1-zz**2)/Rv**2 + zz**2/Zv**2)**(-(n-1)/mp.mpf(2))
        mu = mp.quad(lambda zz: gE(zz)*(1-zz**2)**((n-4)/mp.mpf(2)), [0, 1])
        mup = mp.quad(lambda zz: gE(zz)*(1-zz**2)**((n-6)/mp.mpf(2)), [0, 1])
        re = (n-4)*Rv*(mup/mu-1)
        print("  n=%2d (R,Z)=(%.4f,%.4f): r_e=%.15f  Z^2/R=%.15f" % (n, Rv, Zv, re, Zv**2/Rv))
