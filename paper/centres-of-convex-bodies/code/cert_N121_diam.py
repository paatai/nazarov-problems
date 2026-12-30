# Curated by Paata Ivanisvili
# Rigorous verification (ball arithmetic, python-flint) of the inequalities of Section 9.5 of the paper (last step in the proof of Theorem 6(b)).
# Runs in a few seconds; output: cert_N121_diam.txt.
# Notation (names of the paper in brackets): A = arctan, area(D) = sqrt(D^2-1)/2 + (D^2/2)*arcsin(1/D) [S(D)], g = g(D) = pi/(3*area(D)) [lambda],
#   phi(m) = max_{M>=m} (A(M)-g*M) [Phi], h(V,s) = s*A(V/s) [Psi], q = dh/dV = s^2/(s^2+V^2) in [0,1], p = dh/ds = A(V/s)-V*s/(s^2+V^2) >= 0;
#   h increases in V and s; q decreases in V and increases in s; p increases in V and decreases in s; area increases, g decreases in D.
# Proved (the ranges that are left out are done by hand in Section 9.5):
#  (a1) [this is (9.11)] phi(m)+h(V,t)-h(V+m,1-t)-g*(t^2*V-(1-t^2)*m) < (pi/3)(D-1) for 1.2<=D<=3, 0<=m<=sqrt(D^2-1), 0<=t<=1, 0<=V<=60
#  (a2) 2*phi(0) < (pi/3)(D-1) for 1.2<=D<=3
#  (b)  [this is (9.12)] g(1.2) > 1, and S = h(V,t)-h(V+m,1-t)+A(m)-t^2*(V+m) < (pi/3)(sqrt(1+m^2)-1)
#       for 0<=t<=1, 0<=V<=10, 0<=m<=85/128 (> sqrt(0.44)), except for the corner m<=1/64, V<=3/32
#  (c)  A(t^2*V)+h(V,1-t) > h(V,t) for 1/2<=t<=0.9, 3/64<=V<=0.9
# Rigour: the end points of the boxes are floats, that is, exact dyadic numbers; every value is a ball that contains the true value;
# a comparison of balls is True only if it is certain. Each criterion is monotone in the end points, or the mean value theorem.
from flint import arb, ctx
ctx.prec = 80
A, PI3 = arb.atan, arb.pi() / 3

def h(V, s): return s * A(V / s) if s > 0 else arb(0)
def q(V, s): return s * s / (s * s + V * V)
def p(V, s): return A(V / s) - V * s / (s * s + V * V) if s > 0 else arb.pi() / 2
def g(D): return PI3 / ((D * D - 1).sqrt() / 2 + D * D / 2 * (1 / D).asin())
def crit(G): return (1 / G - 1).sqrt() if G < 1 else arb(0)          # maximum point of A(M)-G*M on M>=0, G exact
def phi(m, G): c = crit(G); M = m if m >= c else c; return A(M) - G * M      # upper bound (the value at c is the global maximum)
def mag(lo, hi): return max(abs(lo).upper(), abs(hi).upper())             # |x| <= mag for lo <= x <= hi

def prove(name, ok, boxes, scale):
    stack, n = list(boxes), 0
    while stack:
        b = stack.pop(); n += 1
        if ok(*[arb(x) for I in b for x in I]): continue
        k = max(range(len(b)), key=lambda i: scale(i, b) * (b[i][1] - b[i][0])); lo, hi = b[k]; c = (lo + hi) / 2
        assert lo < c < hi and n < 10 ** 6, (name, "FAILED", b)
        stack += [b[:k] + ((lo, c),) + b[k + 1:], b[:k] + ((c, hi),) + b[k + 1:]]
    print(name, "proved,", n, "boxes")

def ok_a1(D1, D2, m1, m2, t1, t2, V1, V2):
    if m1 * m1 > D2 * D2 - 1: return True                                  # outside of the domain
    lo, up, T = g(D2).lower(), g(D1).upper(), PI3 * (D1 - 1); H = h(V2, t2) - h(V1 + m1, 1 - t2)
    if phi(m1, lo) + H - lo * t1 ** 2 * V1 + up * (1 - t1 ** 2) * m2 < T: return True
    return bool(m1 >= crit(lo) and A(m2) + H - lo * t1 ** 2 * (V1 + m1) < T)    # here phi(m) = A(m)-g*m on the whole box
def ok_a2(D1, D2): return bool(2 * phi(arb(0), g(D2).lower()) < PI3 * (D1 - 1))
def ok_b(t1, t2, V1, V2, m1, m2):
    r = lambda m: (1 + m * m).sqrt(); W1, W2, s1, s2 = V1 + m1, V2 + m2, 1 - t2, 1 - t1
    if h(V2, t2) - h(W1, s1) + A(m2) - t1 ** 2 * W1 < PI3 * (r(m1) - 1): return True
    t, V, m = (t1 + t2) / 2, (V1 + V2) / 2, (m1 + m2) / 2
    dV = mag(q(V2, t1) - q(W1, s2) - t2 ** 2, q(V1, t2) - q(W2, s1) - t1 ** 2)
    dm = mag(1 / (1 + m2 ** 2) - q(W1, s2) - t2 ** 2 - PI3 * m2 / r(m2), 1 / (1 + m1 ** 2) - q(W2, s1) - t1 ** 2 - PI3 * m1 / r(m1))
    dt = mag(p(V1, t2) + p(W1, s2) - 2 * t2 * W2, p(V2, t1) + p(W2, s1) - 2 * t1 * W1)
    mid = h(V, t) - h(V + m, 1 - t) + A(m) - t ** 2 * (V + m) - PI3 * (r(m) - 1)
    return bool(mid + ((t2 - t1) * dt + (V2 - V1) * dV + (m2 - m1) * dm) / 2 < 0)
def ok_c(t1, t2, V1, V2): return bool(A(t1 ** 2 * V1) + h(V1, 1 - t2) - h(V2, t2) > 0)

prove("(a1)", ok_a1, [((1.2, 3.0), (0.0, 3.0), (0.0, 1.0), (0.0, 60.0))], lambda i, b: (1, 1, 1.5, 1 / (1 + b[3][0]))[i])
prove("(a2)", ok_a2, [((1.2, 3.0),)], lambda i, b: 1)
assert g(arb(1.2) + arb(2) ** -50) > 1
prove("(b)", ok_b, [((0.0, 1.0), (3 / 32, 10.0), (0.0, 1 / 64)), ((0.0, 1.0), (0.0, 10.0), (1 / 64, 85 / 128))],
      lambda i, b: (1, 1 / (1 + b[1][0]), 2)[i])
prove("(c)", ok_c, [((0.5, 0.9), (3 / 64, 0.9))], lambda i, b: 1)
