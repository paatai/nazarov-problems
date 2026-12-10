r"""Paper audit 1 (version 4): symbolic and numerical checks of the elementary steps of Section 7 and Theorem E.
Evidence for the algebra only; every step was also checked by hand.
"""
import itertools
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
ok_all = True


def report(name, ok, extra=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"[{'OK' if ok else 'FAIL'}] {name} {extra}")


p, s, A, kap, t, a, X, tau = sp.symbols("p s A kappa t a X tau", positive=True)

# (7.3): int_0^a t^(p-2)(a-t) dt = a^p/(p(p-1))
r = sp.symbols("r", positive=True)
I = sp.integrate(t ** (r - 1) * (a - t), (t, 0, a))
report("(7.3) layer-cake integral (p = 1 + r)", sp.simplify(I - a ** (1 + r) / ((1 + r) * r)) == 0)

# First proof of Theorem 7.6(a): eps, Lambda, eta and 4(p-1)(Lambda+eps)
eps = kap / (4 * (p - 1))
Lam = A ** 2 / eps
eta = 2 * eps / kap
report("eta = 1/(2(p-1))", sp.simplify(eta - 1 / (2 * (p - 1))) == 0)
report("eps/eta = kappa/2", sp.simplify(eps / eta - kap / 2) == 0)
report("4(p-1)(Lambda+eps) = 16(p-1)^2A^2/kappa + kappa",
       sp.simplify(4 * (p - 1) * (Lam + eps) - (16 * (p - 1) ** 2 * A ** 2 / kap + kap)) == 0)
gain = kap / (4 * (p - 1) * (Lam + eps))
report("gain = kappa^2/(kappa^2+16(p-1)^2A^2)", sp.simplify(gain - kap ** 2 / (kap ** 2 + 16 * (p - 1) ** 2 * A ** 2)) == 0)

# Theorem 7.6(b), first proof: q = s', Lambda = (4(p-1)A^q/kappa)^(s-1)
q = s / (s - 1)
Lb = (4 * (p - 1) * A ** q / kap) ** (s - 1)
term = A ** q * Lb ** (1 - q)
num_ok = True
for sv, pv, Av, kv in itertools.product([1.1, 1.5, 2, 3.7, 10], [1.05, 2, 7], [1, 3.3], [0.51, 0.7]):
    sub = {s: sv, p: pv, A: Av, kap: kv}
    e1 = float(term.subs(sub)) - float(eps.subs(sub))
    e2 = float((4 * (p - 1) * Lb).subs(sub)) - float(((4 * (p - 1) * A) ** s * kap ** (1 - s)).subs(sub))
    g1 = float((kap / (4 * (p - 1) * Lb + kap)).subs(sub))
    g2 = float((kap ** s / (kap ** s + (4 * (p - 1) * A) ** s)).subs(sub))
    num_ok &= abs(e1) < 1e-9 * max(1, abs(float(eps.subs(sub)))) and abs(e2) < 1e-9 * abs(float((4 * (p - 1) * Lb).subs(sub)))
    num_ok &= abs(g1 - g2) < 1e-12
report("Theorem 7.6(b) first proof: A^q Lambda^(1-q) = eps, 4(p-1)Lambda and gain formula", num_ok)

# Second proof: exponent split, root bounds
report("t^(p-2) = t^((p-1)/s') t^((p-1-s)/s)", sp.simplify((p - 1) / q + (p - 1 - s) / s - (p - 2)) == 0)
worst = mp.inf
worst_s2 = mp.inf
for sv in [1.01, 1.2, 1.5, 2, 3, 5, 10, 30]:
    for tv in [mp.mpf(10) ** k for k in range(-8, 9)]:
        lo, hi = mp.mpf(1), mp.mpf(2) + tv
        for _ in range(200):
            mid = (lo + hi) / 2
            if mid ** (sv - 1) * (mid - 1) < tv:
                lo = mid
            else:
                hi = mid
        root = lo
        worst = min(worst, (root - 1) - tv / (tv + 2 ** (sv - 1)))
        if sv == 2:
            worst_s2 = min(worst_s2, (root - 1) - tv / (1 + tv))
report("X^(s-1)(X-1) >= tau  =>  X-1 >= tau/(tau+2^(s-1)) (minimum slack at the root)", worst >= 0, f"min slack {mp.nstr(worst, 5)}")
report("s = 2: X(X-1) >= tau  =>  X-1 >= tau/(1+tau)", worst_s2 >= 0, f"min slack {mp.nstr(worst_s2, 5)}")
report("1+2tau <= (1+tau)^2", sp.expand((1 + tau) ** 2 - (1 + 2 * tau)) == tau ** 2)

# Corollary 7.7
mn = mp.inf
mn2 = mp.inf
mn3 = mp.inf
for Av in [1, 1.5, 3, 10, 140]:
    for pv in [1 + mp.mpf(10) ** -k for k in range(1, 9)] + [1.5, 2, 3, 10, 100, 1e4]:
        pv = mp.mpf(pv)
        x = 1 / (1 + 64 * Av ** 2 * (pv - 1) ** 2)
        mn = min(mn, (1 + x) ** (1 / pv) - 1 - 1 / (66 * Av ** 2 * pv ** 3))
        mn2 = min(mn2, 1 / (2 + 64 * Av ** 2 * (pv - 1) ** 2) - 1 / (66 * Av ** 2 * pv ** 2))
        mn3 = min(mn3, pv / (pv - 1) - (1 + x))
report("Cor 7.7: (1+x)^(1/p)-1 >= 1/(66A^2p^3) for p>1, A>=1", mn >= 0, f"min slack {mp.nstr(mn, 5)}")
report("Cor 7.7: 1/(2+64A^2(p-1)^2) >= 1/(66A^2p^2)", mn2 >= 0, f"min slack {mp.nstr(mn2, 5)}")
report("Theorem E(c): 1+1/(1+64A^2(p-1)^2) <= p/(p-1) (limit interval non-empty)", mn3 > 0)
cls = mp.inf
for sv in [1.01, 1.5, 2, 4]:
    for pv in [2, 2.5, 5, 50]:
        for Av in [1, 2, 50]:
            for kv in [0.5000001, 0.6, 1]:
                lhs = kv ** sv / (kv ** sv + (4 * (pv - 1) * Av) ** sv)
                cls = min(cls, lhs - 0.5 * (8 * Av * (pv - 1)) ** (-sv))
report("Cor 7.7 classes: kappa^s/(kappa^s+(4(p-1)A)^s) >= (1/2)(8A(p-1))^(-s), p>=2", cls >= 0, f"min slack {mp.nstr(cls, 5)}")
fac1 = sp.simplify((sp.Rational(1, 4)) / (sp.Rational(1, 4) + (p - 1) ** 2 * A ** 2) - 1 / (1 + 4 * A ** 2 * (p - 1) ** 2))
fac16 = sp.simplify((sp.Rational(1, 4)) / (sp.Rational(1, 4) + 16 * (p - 1) ** 2 * A ** 2) - 1 / (1 + 64 * A ** 2 * (p - 1) ** 2))
report("kappa=1/2 limits: factor 1 -> 1/(1+4A^2(p-1)^2), factor 16 -> 1/(1+64A^2(p-1)^2)", fac1 == 0 and fac16 == 0)

# Proposition 7.9
val = mp.quad(lambda u: (0.5 * mp.log(1 / (u * (1 - u)))) ** 2, [0, 0.5, 1])
report("Prop 7.9: int_0^1 (1/2 log 1/(u(1-u)))^2 = 2 - pi^2/12", abs(val - (2 - mp.pi ** 2 / 12)) < 1e-20, f"= {mp.nstr(val, 12)}")
v2 = mp.quad(lambda u: mp.log(u) * mp.log(1 - u), [0, 0.5, 1])
report("int_0^1 log u log(1-u) = 2 - pi^2/6", abs(v2 - (2 - mp.pi ** 2 / 6)) < 1e-20)
mxerr = 0
for y1 in [mp.mpf("0.001"), mp.mpf("0.1"), mp.mpf("0.37"), mp.mpf("0.5"), mp.mpf("0.9")]:
    h = lambda c: min(c, 1 - c)
    r = mp.quad(lambda c: (1 if abs(c - y1) <= h(c) else 0) / (2 * h(c)), [mp.mpf(0), y1 / 2, mp.mpf("0.5"), (1 + y1) / 2, 1])
    mxerr = max(mxerr, abs(r - 0.5 * mp.log(1 / (y1 * (1 - y1)))))
report("Prop 7.9: 1D reduction integral = (1/2) log 1/(y1(1-y1))", mxerr < 1e-12, f"max err {mp.nstr(mxerr, 3)}")

# Remark 10.1 (new sentence): threshold and expansion
mxr = 0
for pv in [mp.mpf("1.5"), mp.mpf(2), mp.mpf(10)]:
    x = 1 / (1 + 64 * mp.mpf(140) ** 2 * (pv - 1) ** 2)
    for n in [10, 100, 1000, 10000]:
        thr = 2 * (1 + x) ** (-1 / (n * pv)) - 1
        approx = 1 - 2 / (n * pv) * mp.log(1 + x)
        mxr = max(mxr, abs(thr - approx) * n ** 2)
        lam = thr
        val_at = ((1 + lam) / 2) ** (n * pv) * (1 + x)
        assert abs(val_at - 1) < 1e-20
report("Remark 10.1: ((1+lam)/2)^(np)(1+x_p) = 1 at lam = 2(1+x_p)^(-1/(np))-1; error of expansion is O(n^-2)", mxr < 1, f"max n^2*err {mp.nstr(mxr, 3)}")

# kappa_n > 1/2 and kappa_n -> 1/2
kv = [mp.quad(lambda u: n * u ** (n - 1) / (1 + u), [0, 1]) for n in [1, 2, 3, 10, 100, 1000]]
report("kappa_n > 1/2 for n in {1,2,3,10,100,1000}", all(k > 0.5 for k in kv), str([mp.nstr(k, 8) for k in kv]))

print("ALL OK" if ok_all else "SOME CHECK FAILED")
