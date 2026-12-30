# Curated by Paata Ivanisvili
# Certificate for PLANE_1.md, Part B (planar convex bodies, Steiner point s(K) and centroid c(bd K) of the boundary, diameter).
# It proves the statements (P1)-(P5) of Section B.6.  Ball arithmetic (python-flint), balls of 100 bits; a comparison counts only
# if it is certain; intervals of the parameter are bisected until the check is certain.  Under one second.
# The ends of the intervals are double precision numbers; they are chosen a little outside of the intervals in the text, so that
# the statements hold for the exact decimals.
# Expected last line: "all parts proved".
import math
from flint import arb, ctx
if not __debug__: raise SystemExit("run this program without -O: its checks are assert statements")
ctx.prec = 100
pi = arb.pi()

def H(c, k): S, C = c.sin(), c.cos(); return k * k / 2 * (S / (C * C) + S.atanh()) - S
def K(c):                      # chi -> S = sin chi, k(chi), t(chi), V(chi)
    S, C = c.sin(), c.cos(); a, T = S.atanh(), S / C
    k = (pi - c - S) / (a + T); t = (S + k * a) / pi
    return S, k, t, H(c, k) / pi + (1 - k) * t
def dt(c):                     # N'M - N M' for pi*t = N/M, N = S*tan+artanh(S)*(pi-chi), M = artanh(S)+tan: sign of dt/dchi
    S, C = c.sin(), c.cos(); a, s2, T = S.atanh(), 1 / C, S / C
    return (S + S * s2 ** 2 + s2 * (pi - c) - a) * (a + T) - (S * T + a * (pi - c)) * (s2 + s2 ** 2)
def ball(lo, hi): return (arb(lo) + arb(hi)) / 2 + (arb(hi) - arb(lo)) / 2 * arb(0, 1)
def froot(f, lo=0.0, hi=1.5707963):   # floating point bisection for an increasing function; only a guess, always verified in balls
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

# Gamma = 2 pi C_D = max V/t on [0.7,1.2]: Glo <= Gamma (value at one point), Gamma <= Ghi (proved below)
S, k, t, V = K(arb("1.02531212")); Glo = V / t; Ghi = arb("0.2549583472")
assert Glo > arb("0.254958347")
print("Gamma >=", Glo.str(12), "  C_D >=", (Glo / 2 / pi).str(12), "  C_D <=", (Ghi / 2 / pi).str(12))
ca, cb = 0.6999, 1.2001; c2 = arb("1.2"); tb = K(c2)[2]
assert arb("0.475") < K(arb("0.7"))[2] < arb("0.48") and K(arb("0.7"))[1] > 1 and arb("0.423") < tb < arb("0.424")

def qmin_up(k):                # a number q with (1-k)*cos q <= (pi/2-q)*sin q for all k in the ball (nearly the smallest one)
    k1 = float(k.lower()); q = froot(lambda q: (math.pi / 2 - q) * math.tan(q) - (1 - k1)) + 1e-10
    assert (1 - k) * arb(q).cos() < (pi / 2 - q) * arb(q).sin()
    return q
def value(t, k, q):            # right side of (B.6) with Glo <= Gamma in the place of Gamma, an upper bound of W - Gamma*diam K
    c = chi(pi * (1 - t), k) if k > 0 else None
    if c is None or not q < c: return arb(1)   # not decided: bisect
    S, s = c.sin(), q.sin(); P = pi * t / (2 * S)
    v = H(c, k) / pi + (1 - k) * t + t * s * s * pos(q / s - (1 - k) / (1 + q.cos()) - P)
    b = P * (S / s - 1) / Ghi; b = arb(1) if b > 1 else (arb(0) if not b > 0 else arb(b.lower()))
    return v - Glo * ((1 - b) / pi + b * t)
def kq(a, b):                              # k = 1 - (pi/2-q)*tan q for q in [a, b]; it decreases with q
    f = lambda x: 1 - (pi / 2 - arb(x)) * arb(x).tan()
    lo, hi = arb(f(b).lower()), arb(f(a).upper()); return (lo + hi) / 2 + (hi - lo) / 2 * arb(0, 1)
S2, k2, t2, V2 = K(c2); q2 = arb("0.746"); assert (1 - k2) * q2.cos() < (pi / 2 - q2) * q2.sin()      # (*) for q_2

# (P1)
def ok3(c, a, b):
    S, k, t, V = K(c); P = pi * t / (2 * S)
    if not dt(c) < 0: return False
    q = arb("0.1") if k > arb("0.9") else (arb(qmin_up(k)) if k < 1 else None)
    if q is None: return False
    s = q.sin(); assert (1 - k) * q.cos() < (pi / 2 - q) * s
    return bool(q < c and q / s - (1 - k) / (1 + q.cos()) < P and Ghi * s < P * (S - s))
prove("P1", ok3, ca, cb)
s = q2.sin(); P = pi * tb / (2 * S2)                                                   # chi = 1.2 with the number q2
assert q2 < c2 and q2 / s - (1 - k2) / (1 + q2.cos()) < P and Ghi * s < P * (S2 - s); print("P1 at chi = 1.2 with q2 proved")
# (P2): with D = -(t*(k/cos - cos) + H/pi) one has d(V/t)/dchi = D*t'/t^2
def D(c): S, k, t, V = K(c); return -(t * (k / c.cos() - c.cos()) + H(c, k) / pi)
prove("P2, D < 0 up to 1.02531", lambda c, a, b: bool(D(c) < 0), ca, 1.0253101)
prove("P2, D > 0 from 1.025314", lambda c, a, b: bool(D(c) > 0), 1.0253139, cb)
c = ball(1.0253099, 1.0253141); M = c.sin().atanh() + c.tan(); assert abs(D(c) * dt(c) / (pi * M * M * K(c)[2] ** 2)) * arb("0.000004") < Ghi - Glo
prove("P3, t = 0.372", lambda q, a, b: bool(value(arb("0.372"), kq(a, b), q) < 0), 0.7459, 1.5608)
prove("P4, q = q2, k = k(1.2)", lambda t, a, b: bool(value(t, k2, q2) < 0), 0.3719, float(tb.upper()) + 1e-9)
# (P5): three inequalities for numbers
U0 = lambda t: -1 / pi + pi / 2 * (arb(1) / 2 - t) ** 2
e = arb("0.0001")
assert kq(1.5606, 1.5608) < e / 2 and pi / 2 - 1 + e / 2 < pi * arb("0.372") / 2
assert U0(arb("0.372")) + arb("0.372") + e < Glo / pi and pi / 8 - 1 / pi < Glo / pi
c = chi(pi * arb("0.525"), arb(1)); U1 = H(c, arb(1)) / pi; print("P5, U_1(0.475) =", U1.str(8), "  0.475*Gamma >=", (Glo * arb("0.475")).str(8))
assert U1 < Glo * arb("0.475")
print("q2 =", q2.str(8), "  k(1.2) =", k2.str(8), "  t(1.2) =", tb.str(8)); print("all parts proved")
