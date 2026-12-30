# Curated by Paata Ivanisvili
"""The 'sharper test' of Section 24.1 (parity constant K_e of the tilted law).
(1) The displayed inequality  2sp-(1+H/l)s^2-gl(p-s)^2 <= p^2(1-gH)/(1+H/l+gl)  is FALSE; the maximum over s is
    p^2(1+gl-gH)/(1+H/l+gl)  (g=gamma, l=lambda).
(2) Repair: for a centered law with density exp(-V)1_Omega, Omega convex, V''>=g Id, covariance Sigma, one has
    Var(Y'DY) <= 4 eta Tr(|D|Sigma|D|Sigma),  eta+g*lam*eta^2=2,  lam = least eigenvalue of Sigma
    (instead of 8 Tr(..)), by keeping the term with V'' in the proof of the quadratic variance theorem.  So p^2<=eta*b_1.
    With this the printed test implies the correct one for every 90<=n<=164, because lam is large enough (checked here)."""
from ivl import *
import sympy as sp
import hi_ind as hi
s, p, H, l, g = sp.symbols('s p H l g', positive=True)
f = 2 * s * p - (1 + H / l) * s ** 2 - g * l * (p - s) ** 2
s0 = sp.solve(sp.diff(f, s), s)[0]
mx = sp.simplify(f.subs(s, s0))
assert sp.simplify(mx - p ** 2 * (1 + g * l - g * H) / (1 + H / l + g * l)) == 0
printed = p ** 2 * (1 - g * H) / (1 + H / l + g * l)
ex = {p: 1, H: 1, l: 1, g: 1}
print("(1) max over s:", sp.factor(mx), "| printed bound:", printed, "| example H=l=g=p=1: max", mx.subs(ex), " printed", printed.subs(ex))
assert mx.subs(ex) > printed.subs(ex)
b1 = Q("1.00707")


def root(test, a=1.0, b=9.0):
    for _ in range(45):
        m = (a + b) / 2
        if test(Q(Fraction(m))):
            b = m
        else:
            a = m
    return Q(Fraction(b))


# kappa(R)=R^3 exp(1.65(1-R^2)):  (1-kappa)_+^2 <= .15 R (1-R^2)^2 for R>=.8
kap = lambda R: R ** 3 * (Q("1.65") * (1 - R * R)).exp()
t1 = lambda R: bool(Q("0.15") * R * (1 - R * R) ** 2 > (1 - kap(R)) ** 2) or bool(kap(R) > 1)
n1 = cover(t1, Fraction(8, 10), Fraction(98, 100)) + cover(t1, Fraction(102, 100), Fraction(3))
R = fival(Fraction(98, 100), Fraction(102, 100))
D = abs(kap(R) * (3 / R - Q("3.3") * R)); assert D ** 2 < Q("0.15") * R * Q("1.98") ** 2
assert Q("1.65").exp() - Q("2.65") < Q("2.6")
assert (1 - kap(Q("0.7"))) ** 2 / Q("0.7") < Q("0.06")      # kappa'/kappa = 3/R-3.3R>0 for R<.95
print("(2) kappa inequality ok (%d boxes)" % n1)
out = []
for n in range(90, 165):
    N = arb(n); g_ = Q(Fraction(33, 10 * n))
    # entry bounds at the worst corner r=a_n/n, h_*=0
    an = Q(Fraction(n, 2)) * (arb.pi() * (N + 2)).log() - Q(Fraction(n, 2) + 1).lgamma() - Q("1.2296") * n
    r = Fraction(float((an / n).upper())) + Fraction(1, 10 ** 6)
    class E: pass
    D_ = E(); D_.n = n; D_.N = N; D_.eta = (N + 3) * (N + 4) / ((N + 1) * (N + 2))
    if n >= 130:
        e = hi.entry(D_, Fraction(0), r, Fraction(0), Fraction(1))
    else:
        # start of Section 16 for n<130: alpha 1.81, delta 3.486
        import types
        src = hi.entry
        code = src.__code__
        def entry90():
            hiQ = hi.Q
            def Q2(x):
                return hiQ("1.81") if x == "1.74" else hiQ("3.486") if x == "2.850" else hiQ(x)
            hi.Q = Q2
            try:
                return src(D_, Fraction(0), r, Fraction(0), Fraction(1))
            finally:
                hi.Q = hiQ
        e = entry90()
    v, A2, L = e['v'], e['A2'], e['L']
    # E_*(1-kappa)_+^2 <= .15 v + .06 P(R<.8) + int_{R<.7} R^-1 (kappa increases below .8 and kappa(.7)>.795)
    q = (Q("0.15") * v + Q("0.06") * Q("0.38") * (Q("0.8") / L) ** n + Q("0.38") * (Q("0.7") / L) ** n * N / ((N - 1) * Q("0.7"))) * (1 + A2)
    lam = (1 - q.sqrt()) / (1 + Q("2.6") * v)
    eta = (-1 + (1 + 8 * g_ * lam).sqrt()) / (2 * g_ * lam)
    # printed test  =>  correct test, for every H in [1.5,4.5]
    n2 = 0
    for i in range(300):
        H_ = fival(Fraction(3, 2) + Fraction(i, 100), Fraction(3, 2) + Fraction(i + 1, 100))
        assert (b1 ** 2 - g_ * H_) * (b1 + H_ + g_ * b1 ** 2) > eta / 2 * b1 ** 2 * (1 + g_ * b1 - g_ * H_) * (b1 + H_ + g_)
    HH = lambda k: k / (1 + g_ * k)
    kp = root(lambda k: g_ * k * k / (1 + g_ * k) > (b1 ** 2 - g_ * HH(k)) / (b1 + HH(k) + g_))
    kc = root(lambda k: g_ * k * k / (1 + g_ * k) > b1 ** 2 * (1 + g_ * b1 - g_ * HH(k)) / (b1 + HH(k) + g_ * b1 ** 2))
    kr = root(lambda k: g_ * k * k / (1 + g_ * k) > eta / 2 * b1 ** 2 * (1 + g_ * b1 - g_ * HH(k)) / (b1 + HH(k) + g_ * b1 ** 2))
    out.append((n, up(kp), up(kc), up(kr), lo(lam), up(eta)))
    assert kr < kp or up(kr) <= up(kp) * (1 + 1e-9)
print("    n   K_e printed   K_e corrected   K_e with the repaired variance bound   lambda_min>=   eta<=")
for o in out:
    if o[0] in (90, 98, 107, 115, 116, 124, 140, 164):
        print("  %3d   %.4f        %.4f          %.4f                                 %.3f          %.4f" % o)
print("repair verified for every n=90..164 (uniformly in r and h_*)")
