"""Auditor 1 (v2): independent symbolic and numerical checks of the algebra in Sec. 8.

Checks, from the definitions in main.tex (not from code/h1_identities.py):
  1. share identities (8.3)-(8.5) and Gamma^- + m + Gamma^+ = 1 - s;
  2. Remark 8.10(c): (1-s)v - s m = -s(1-s)t for a single interior gap;
  3. Prop. 8.6: two-gap algebra forces a_2 = b_1;
  4. Prop. 8.7(d): z < b for one interior gap, and the uniform example;
  5. Lemma 2.2(b),(c) and the self-similarity S(eta+(1-kappa eta)xi) = S(eta)S(xi) (Remark 8.10(a));
  6. Lemma 2.1: phi'(u) = delta (phi(u)/u)^(1-kappa);
  7. Prop. K2 (8.8): Cauchy-Schwarz gap and the false linear form;
  8. Hoelder for power means used in Step 3 of Prop. K2 and in (8.6) (random test);
  9. Remark 8.11(b): weighted AM-GM step.
"""
import random

import sympy as sp

ok = True


def check(name, expr):
    global ok
    e = sp.simplify(expr)
    good = e == 0
    ok &= good
    print(f"{'OK ' if good else 'BAD'} {name}: residual = {e}")


u, m, s, t = sp.symbols("u m s t", real=True)
v = 1 - u - m
Gm = u - s * t
Gp = v - s * (1 - t)
check("Gamma^- + m + Gamma^+ = 1 - s", Gm + m + Gp - (1 - s))
check("(8.3) (1-s)(m+v) - m = s(u-t) + Gamma^+", (1 - s) * (m + v) - m - (s * (u - t) + Gp))
check("(8.4) (1-s)(u+m) - m = s(t-(1-v)) + Gamma^-", (1 - s) * (u + m) - m - (s * (t - (1 - v)) + Gm))
check("(8.5a) (1-s)t - (t-u) = Gamma^-", (1 - s) * t - (t - u) - Gm)
check("(8.5b) (1-s)(1-t) - (1-t-v) = Gamma^+", (1 - s) * (1 - t) - (1 - t - v) - Gp)

# Remark 8.10(c): one interior gap, C = K \ J, so Gamma^- = Gamma^+ = 0: u = s t, v = s(1-t), m = 1-s.
sub = {u: s * t}
expr = ((1 - s) * v - s * m).subs(sub).subs(m, 1 - s)
check("Rem 8.10(c) (1-s)v - s m = -s(1-s)t", expr - (-s * (1 - s) * t))
check("Rem 8.10(c) consistency v = s(1-t)", (v.subs(sub).subs(m, 1 - s)) - s * (1 - t))

# Prop 8.6: s t1 = F(a1), s t2 = F(a1) + F(a2) - F(b1), t1 = F(b1), t2 = F(a2).
Fa1, Fb1, Fa2 = sp.symbols("Fa1 Fb1 Fa2", real=True)
t1, t2 = Fb1, Fa2
diff = (s * t2 - s * t1) - ((Fa1 + Fa2 - Fb1) - Fa1)
check("Prop 8.6 s(t2-t1) - (F(a2)-F(b1)) = -(1-s)(F(a2)-F(b1))", diff + (1 - s) * (Fa2 - Fb1))

# Prop 8.7(d): s = 1-m, F(a) = F(b) - m.  F(a)/s >= F(b)  <=>  m (F(b) - 1) >= 0.
Fb = sp.symbols("Fb", positive=True)
lhs = (Fb - m) - Fb * (1 - m)  # F(a) - F(b) s
check("Prop 8.7(d) F(a) - F(b)s = m(F(b)-1)", lhs - m * (Fb - 1))
a, b = sp.symbols("a b", positive=True)
z = a / (1 - b + a)  # uniform on (0,1): z = F^{-1}(F(a)/s) = a/(1-(b-a))
check("Prop 8.7(d) uniform: z - a = a(b-a)/(1-b+a)", z - a - a * (b - a) / (1 - b + a))

# Lemma 2.2 and the self-similarity of S (kappa != 0 symbolic, kappa = 0 separately).
k, d, xi, eta, th = sp.symbols("kappa delta xi eta theta", positive=True)


def S(x, kk):
    return sp.exp(-x) if kk == 0 else (1 - kk * x) ** (1 / kk)


def phi(uu, kk, dd):
    return uu ** dd if kk == 0 else (dd * uu ** kk + 1 - dd) ** (1 / kk)


for kk in [sp.Rational(1, 2), sp.Rational(1, 3), sp.Integer(-1), -sp.Rational(5, 2), 0]:
    x0, e0, d0 = sp.Rational(3, 7), sp.Rational(2, 9), sp.Rational(5, 11)
    if kk > 0:
        x0, e0 = x0 / (2 * kk) / 2, e0 / (2 * kk) / 2
    lhs = S(e0 + (1 - kk * e0) * x0, kk)
    rhs = S(e0, kk) * S(x0, kk)
    val = sp.N(lhs - rhs, 50)
    good = abs(val) < 1e-45
    ok &= good
    print(f"{'OK ' if good else 'BAD'} S(eta+(1-k eta)xi)=S(eta)S(xi), kappa={kk}: {val}")
    val = sp.N(phi(S(x0, kk), kk, d0) - S(d0 * x0, kk), 50)
    good = abs(val) < 1e-45
    ok &= good
    print(f"{'OK ' if good else 'BAD'} phi(S(xi)) = S(delta xi), kappa={kk}: {val}")

# symbolic kappa: S(eta+(1-k eta)xi)^k = S(eta)^k S(xi)^k
check("S^k self-similarity (symbolic kappa)", (1 - k * (eta + (1 - k * eta) * xi)) - (1 - k * eta) * (1 - k * xi))
check("phi(S(xi))^k = S(delta xi)^k (symbolic kappa)", (d * (1 - k * xi) + 1 - d) - (1 - k * d * xi))

# Lemma 2.1: phi'(u) = delta (phi(u)/u)^(1-kappa), kappa symbolic
uu = sp.symbols("u", positive=True)
ph = (d * uu ** k + 1 - d) ** (1 / k)
for kk in [sp.Rational(1, 2), -2, sp.Rational(-1, 3), sp.Rational(3, 4)]:
    for u0 in [sp.Rational(1, 5), sp.Rational(2, 3)]:
        expr = (sp.diff(ph, uu) - d * (ph / uu) ** (1 - k)).subs({k: kk, uu: u0, d: sp.Rational(2, 7)})
        val = sp.N(expr, 40)
        good = abs(val) < 1e-35
        ok &= good
        print(f"{'OK ' if good else 'BAD'} phi' formula kappa={kk}, u={u0}: {val}")

# Prop K2 (8.8): ((1-th)+th a)((1-th)+th c) - ((1-th)+th sqrt(ac))^2 = th(1-th)(sqrt a - sqrt c)^2
A_, C_ = sp.symbols("A C", positive=True)  # A = sqrt(T1'), C = sqrt(d2 T2)
lhs = ((1 - th) + th * A_ ** 2) * ((1 - th) + th * C_ ** 2) - ((1 - th) + th * A_ * C_) ** 2
check("(8.8) CS gap = th(1-th)(A-C)^2", lhs - th * (1 - th) * (A_ - C_) ** 2)
lhs = ((1 - th) + th * A_ ** 2) * ((1 - th) + th * C_ ** 2) - ((1 - th) + th * A_ ** 2 * C_ ** 2)
check("false linear form difference = -th(1-th)(1-T1')(1-d2T2)", lhs + th * (1 - th) * (1 - A_ ** 2) * (1 - C_ ** 2))
print("    note: the CS gap vanishes for every A, C when theta in {0,1}; 'equality iff T1'=d2T2' needs theta in (0,1)")


# Hoelder for power means: M_g(a;eta) M_{1/2}(c;eta) >= M_k(ac;eta), 1/k = 1/g + 2 (n = 2), and
# M_g(a) M_1(c) >= M_k(ac), 1/k = 1/g + 1 (n = 1, as in (8.6)).
def M(p, x, y, w):
    if p == 0:
        return x ** w * y ** (1 - w)
    if p == float("inf"):
        return max(x, y)
    return (w * x ** p + (1 - w) * y ** p) ** (1 / p)


random.seed(1)
worst = {1: 1e9, 2: 1e9}
count = {1: 0, 2: 0}
for n in (1, 2):
    while count[n] < 200000:
        kap = random.choice([random.uniform(-6, 0.95 / n), 0.0, 1 / n])
        g = float("inf") if kap == 1 / n else (0.0 if kap == 0 else kap / (1 - n * kap))
        q = 1.0 / n
        a1, a2, c1, c2 = (random.lognormvariate(0, 1) for _ in range(4))
        w = random.random()
        try:
            lhs = M(g, a1, a2, w) * M(q, c1, c2, w)
            rhs = M(kap, a1 * c1, a2 * c2, w)
        except (OverflowError, ZeroDivisionError):
            continue
        count[n] += 1
        worst[n] = min(worst[n], lhs / rhs - 1)
for n in (1, 2):
    good = worst[n] > -1e-12
    ok &= good
    print(f"{'OK ' if good else 'BAD'} Hoelder for means, n={n}: min(lhs/rhs - 1) over 2e5 random cases = {worst[n]:.3e}")

# Remark 8.11(b): delta + (1-delta) a >= a^(1-delta)  (weighted AM-GM), equality iff a = 1
worst = 1e9
for _ in range(200000):
    dd = random.random()
    aa = random.lognormvariate(0, 2)
    worst = min(worst, dd + (1 - dd) * aa - aa ** (1 - dd))
good = worst > -1e-12
ok &= good
print(f"{'OK ' if good else 'BAD'} AM-GM delta+(1-delta)a >= a^(1-delta): min difference = {worst:.3e}")

print("ALL OK" if ok else "SOME CHECK FAILED")
