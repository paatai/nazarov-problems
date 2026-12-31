# Curated by Paata Ivanisvili
# Certificate for the one-variable checks in N121, Results 1e and 1f (plane, Steiner point s and boundary centroid c(bd K)): see notes_F.md.
# Needs python-flint. Balls of 100 bits; a comparison counts only if it is certain; parameter intervals are bisected until the check is certain.
import math
from flint import arb, ctx
ctx.prec = 100
pi = arb.pi()

def K(c):                      # chi -> S = sin chi, k(chi), t(chi), V(chi)   (stationary multiplier for a flat chord)
    S, C = c.sin(), c.cos(); a, T = S.atanh(), S / C
    k = (pi - c - S) / (a + T); t = (S + k * a) / pi
    return S, k, t, H(c, k) / pi + (1 - k) * t
def H(c, k): S, C = c.sin(), c.cos(); return k * k / 2 * (S / (C * C) + S.atanh()) - S
def dt(c):                     # sign of dt/dchi: N'M - N M' for pi*t = N/M
    S, C = c.sin(), c.cos(); a, s2, T = S.atanh(), 1 / C, S / C
    return (S + S * s2 ** 2 + s2 * (pi - c) - a) * (a + T) - (S * T + a * (pi - c)) * (s2 + s2 ** 2)
def ball(lo, hi): return (arb(lo) + arb(hi)) / 2 + (arb(hi) - arb(lo)) / 2 * arb(0, 1)
def froot(f, lo=0.0, hi=1.5707963):   # float bisection for an increasing function; only a guess, always verified in balls
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return hi
def chi(X, k):                 # enclosure of the root of c + k*tan c = X (X, k balls)
    f = lambda c: c + k * c.tan() - X; X1, X2, k1, k2 = float(X.lower()), float(X.upper()), max(float(k.lower()), 0.0), float(k.upper())
    a = max(froot(lambda c: c + k2 * math.tan(c) - X1) - 1e-11, 0.0); b = min(froot(lambda c: c + k1 * math.tan(c) - X2) + 1e-11, 1.5707963)
    return ball(a, b) if (f(arb(a)) < 0 or a == 0.0) and f(arb(b)) > 0 else None
def pos(x): return arb(0) if x < 0 else (x if x > 0 else ball(0, float(x.upper()) + 1e-15))
def prove(name, ok, lo, hi):
    st, n = [(lo, hi)], 0
    while st:
        a, b = st.pop(); n += 1
        if ok(ball(a, b), a, b): continue
        m = (a + b) / 2; assert a < m < b and n < 200000, (name, "FAILED", a, b)
        st += [(a, m), (m, b)]
    print(name, "proved,", n, "intervals")

# constants
f1 = lambda c: c + 2 * c.sin() + c.cos() * c.sin().atanh() - pi
assert f1(arb("0.90824286216")) < 0 < f1(arb("0.90824286217"))
c1 = ball(0.90824286216, 0.90824286217); W = ((2 - c1.cos()) * (pi - c1) - 3 * c1.sin()) / (2 * pi)
S, k, t, V = K(arb("1.02531212")); Glo = V / t; Ghi = arb("0.25495835")
print("C (mean width) =", (W / 2).str(12), " Gamma >=", Glo.str(12), " C (diameter) >=", (Glo / 2 / pi).str(12))
ca, cb = 0.7, 1.2; tb = K(arb(cb))[2]                        # part III: chi in [ca, cb]; t(ca) > 0.475, t(cb) =: tb = 0.4233...
assert K(arb(ca))[2] > arb("0.475") and arb("0.423") < tb < arb("0.424")

def qmin_up(k):                # float q with (1-k)*cot q <= pi/2 - q for all k in the ball (nearly the smallest one)
    k1 = float(k.lower()); q = froot(lambda q: (math.pi / 2 - q) * math.tan(q) - (1 - k1)) + 1e-10
    assert (1 - k) * arb(q).cos() < (pi / 2 - q) * arb(q).sin()
    return q
def value(t, k, q, diam):                 # upper bound of W (mean width) or of W - Gamma*max(1/pi, t*rho) (diameter)
    c = chi(pi * (1 - t), k) if k > 0 else None
    if c is None or not q < c: return arb(1)   # not decided: bisect
    S, s = c.sin(), q.sin(); P = pi * t / (2 * S)
    v = H(c, k) / pi + (1 - k) * t + t * s * s * pos(q / s - (1 - k) / (1 + q.cos()) - P)
    if not diam: return v
    b = P * (S / s - 1) / Ghi; b = arb(1) if b > 1 else (arb(0) if not b > 0 else arb(b.lower()))
    return v - Glo * ((1 - b) / pi + b * t)
def kq(a, b):                              # smallest admissible k = 1 - (pi/2-q)*tan q for q in [a, b]; it decreases with q
    f = lambda x: 1 - (pi / 2 - arb(x)) * arb(x).tan()
    lo, hi = arb(f(b).lower()), arb(f(a).upper()); return (lo + hi) / 2 + (hi - lo) / 2 * arb(0, 1)
S2, k2, t2, V2 = K(arb(cb)); q2 = qmin_up(k2)

# III: t decreases with chi, R = 0, and the diameter condition holds at q = qmin(k(chi))
def ok3(c, a, b):
    S, k, t, V = K(c); P = pi * t / (2 * S)
    if not dt(c) < 0: return False
    q = arb("0.1") if k > arb("0.9") else (arb(qmin_up(k)) if k < 1 else None)      # both conditions are monotone in q
    if q is None: return False
    s = q.sin(); assert (1 - k) * q.cos() < (pi / 2 - q) * s
    return bool(q < c and q / s - (1 - k) / (1 + q.cos()) < P and Ghi * s < P * (S - s))
prove("III", ok3, ca, cb)
# V/t has its only maximum near 1.025312: with D = -(t*(k/cos - cos) + H/pi) one has d(V/t)/dchi = D*t'/t^2
def D(c): S, k, t, V = K(c); return -(t * (k / c.cos() - c.cos()) + H(c, k) / pi)
prove("III, V/t increasing up to 1.02531", lambda c, a, b: bool(D(c) < 0), ca, 1.02531)
prove("III, V/t decreasing from 1.025314", lambda c, a, b: bool(D(c) > 0), 1.025314, cb)
c = ball(1.02531, 1.025314); M = c.sin().atanh() + c.tan(); assert abs(D(c) * dt(c) / (pi * M * M * K(c)[2] ** 2)) * arb("0.000004") < Ghi - Glo
prove("II mean width, t = tb", lambda q, a, b: bool(value(tb, kq(a, b), q, False) < W), q2, 1.5607)
prove("II diameter, t = 0.372", lambda q, a, b: bool(value(arb("0.372"), kq(a, b), q, True) < 0), q2, 1.5607)
prove("II' diameter, q = q2, k = k2", lambda t, a, b: bool(value(t, k2, arb(q2), True) < 0), 0.372, float(tb.upper()))
# I and IV by hand formulas
U0 = lambda t: -1 / pi + pi / 2 * (arb(1) / 2 - t) ** 2
e = arb("0.0001")                         # q in [1.5607, pi/2]: 0 <= k <= 4e-5, U_k <= U_0 + k, and q/sin q - (1-k)/(1+cos q) < P
assert U0(tb) + tb + e < W and U0(arb("0.372")) + arb("0.372") + e < Glo / pi and pi / 8 - 1 / pi < Glo / pi
assert kq(1.5607, 1.5608) < e / 2 and pi / 2 - 1 + arb("0.0112") < pi * arb("0.372") / 2
c = chi(pi * arb("0.525"), arb(1)); U1 = H(c, arb(1)) / pi; q = arb(ca); print("U_1(0.475) =", U1.str(8))
assert U1 < W and U1 < Glo * arb("0.475") and q < c and q / q.sin() < pi * arb("0.475") / (2 * c.sin())
print("I, IV proved")
