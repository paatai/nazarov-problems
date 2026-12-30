# Curated by Paata Ivanisvili
# Second paper audit of N121: independent proof of the inequalities of Section 9.5 (last step of Theorem 6(b)).
# Only Python integers are used: no floating point, no library for elementary functions, no interval library.
#
# A number x is represented by the integer X = x*2^60.  Every box has dyadic end points, so these are exact.
#   mul/div/sqrt are rounded in the direction that is needed;  arctan is computed by at_lo / at_hi (own series, error bound below).
#
# Mathematical route (different from the two programs of the paper).  With W = V+m the left side of (9.11) is
#   L = Theta(m) + Psi(V,t) - Psi(W,1-t) - lam*t^2*W,   Theta(m) = Phi(m)+lam*m = max_{M>=m} (A(M)-lam*(M-m)),
# and each of the terms is nonincreasing in lam.  So on D in [D1,D2] it is enough to take lam = lam(D2) in L and D = D1 on the right.
# This leaves a function F(m,V,t) of three variables with the partial derivatives
#   F_m = min(lam,1/(1+m^2)) - q(W,1-t) - lam*t^2,  F_V = q(V,t) - q(W,1-t) - lam*t^2,  F_t = p(V,t) + p(W,1-t) - 2*lam*t*W,
#   q(V,s) = s^2/(s^2+V^2),  p(V,s) = A(z)-z/(1+z^2), z = V/s.
# On a box: a variable in which the derivative has a constant sign is moved to the better end point; in the other variables the
# mean value theorem is used about the midpoint.  (Alternatively the bound that is monotone in the end points.)
# For V >= 20 I use by hand:  L <= A(1/20) + pi*t - 20*lam*t^2 <= 1/20 + pi^2/(80*lam), and this is < (pi/3)(D-1) for 1.2 <= D <= 3 [checked: (H)].
#
# Error bound for arctan: 0 <= y <= 1, c = k/16 with |y-c| <= 1/32, u = (y-c)/(1+c*y), |u| <= 1/32, A(y) = A(c)+u-u^3/3+...-u^11/11 + e, |e| <= |u|^13/13 < 2^-68.
# Each integer operation has an error of at most 1 unit (2^-60), and errors are not enlarged by more than a factor 2; there are fewer than 40 operations.
# So the total error is less than 200 units;  GUARD = 1024 units is added in both directions.
import sys, time
from math import isqrt
P = 60
ONE = 1 << P
GUARD = 1 << 10

def _atan_series(num, den, bits):                      # arctan(num/den) for 0 < num/den <= 15/16 or small, error < 2^-(bits-14)
    x = (num << bits) // den
    x2 = (x * x) >> bits
    s, term, n, sign = 0, x, 1, 1
    while term > 0:
        s += sign * (term // n)
        term = (term * x2) >> bits
        n += 2
        sign = -sign
    return s
B = 256
PI_B = 4 * (4 * _atan_series(1, 5, B) - _atan_series(1, 239, B))       # Machin
TAB = [0] + [_atan_series(k, 16, B) for k in range(1, 16)] + [PI_B // 4]
TAB = [(v >> (B - P)) for v in TAB]                    # error <= 1 unit
PI = PI_B >> (B - P)
PI_LO, PI_HI = PI - 2, PI + 2

def _at(y):                                            # 0 <= y <= ONE; approximation of arctan with an error < 200 units
    k = (y * 16 + (ONE >> 1)) >> P
    c = (k * ONE) >> 4                                 # exact
    u = ((y - c) << P) // (ONE + ((c * y) >> P))
    v = (u * u) >> P
    # u*(1 - v*(1/3 - v*(1/5 - v*(1/7 - v*(1/9 - v/11)))))
    r = ONE // 9 - ((v * (ONE // 11)) >> P)
    r = ONE // 7 - ((v * r) >> P)
    r = ONE // 5 - ((v * r) >> P)
    r = ONE // 3 - ((v * r) >> P)
    r = ONE - ((v * r) >> P)
    return TAB[k] + ((u * r) >> P)
def at_lo(x):                                          # x >= 0 (scaled); lower bound of arctan
    if x <= ONE: return max(0, _at(x) - GUARD)
    y = -((-(ONE << P)) // x)                          # 1/x rounded up
    return (PI_LO // 2) - _at(min(y, ONE)) - GUARD
def at_hi(x):
    if x <= ONE: return min(x, _at(x) + GUARD)         # arctan x <= x
    y = (ONE << P) // x
    return (PI_HI // 2 + 1) - _at(y) + GUARD
def at_inf_hi(): return PI_HI // 2 + 1
mul_lo = lambda a, b: (a * b) >> P                     # floor
mul_hi = lambda a, b: -((-(a * b)) >> P)               # ceil
div_lo = lambda a, b: (a << P) // b                    # b > 0
div_hi = lambda a, b: -((-(a << P)) // b)
sq_lo = lambda a: isqrt(a << P)
sq_hi = lambda a: isqrt(a << P) + 1

# --- the functions Psi, q, p on boxes (monotone in both variables) ---
def Psi_lo(V, s): return 0 if s <= 0 else max(0, mul_lo(s, at_lo(div_lo(V, s))))
def Psi_hi(V, s): return 0 if s <= 0 else min(V, mul_hi(s, at_hi(div_hi(V, s))))
def q_lo(V, s):                                        # s^2/(s^2+V^2): decreasing in V, increasing in s
    if s <= 0: return 0
    z = div_hi(V, s); return div_lo(ONE, ONE + mul_hi(z, z))
def q_hi(V, s):
    if s <= 0: return ONE if V <= 0 else 0
    z = div_lo(V, s); return div_hi(ONE, ONE + mul_lo(z, z))
def p_z_lo(z): return max(0, at_lo(z) - div_hi(z, ONE + mul_lo(z, z)))
def p_z_hi(z): return at_hi(z) - div_lo(z, ONE + mul_hi(z, z))
def p_lo(V, s): return p_z_lo(div_lo(V, s))            # increasing in V, decreasing in s; s > 0
def p_hi(V, s): return at_inf_hi() if s <= 0 else p_z_hi(div_hi(V, s))

# --- lambda(D) = (pi/3)/S(D),  S(D) = r/2 + D^2/2*(pi/2 - arctan r), r = sqrt(D^2-1) ---
def S_bounds(D):
    D2lo, D2hi = mul_lo(D, D), mul_hi(D, D)
    rlo, rhi = sq_lo(max(0, D2lo - ONE)), sq_hi(max(0, D2hi - ONE))
    # r/2 - D^2/2*arctan r  is not monotone in r by itself, so use both bounds separately
    lo = rlo // 2 + mul_lo(D2lo // 2, PI_LO // 2 - at_hi(rhi)) - 4
    hi = rhi // 2 + 1 + mul_hi(D2hi // 2 + 1, PI_HI // 2 + 1 - at_lo(rlo)) + 4
    return lo, hi
def lam_lo(D): return div_lo(PI_LO // 3, S_bounds(D)[1])
def lam_hi(D): return div_hi(PI_HI // 3 + 1, S_bounds(D)[0])
def crit_bounds(l):                                    # maximum point of A(M)-l*M on [0,inf): sqrt(1/l-1) if l < 1, else 0
    if l >= ONE: return 0, 0
    return sq_lo(max(0, div_lo(ONE, l) - ONE)), sq_hi(div_hi(ONE, l) - ONE)
def Theta_hi(m, l, c):                                 # upper bound of max_{M>=m}(A(M)-l*(M-m)) for the exact number l; c = crit_bounds(l)
    c1, c2 = max(m, c[0]), max(m, c[1])
    return at_hi(c2) - mul_lo(l, c1 - m)

def PI3_lo(x): return mul_lo(PI_LO, x) // 3            # lower bound of (pi/3)*x for x >= 0
def PI3_hi(x): return mul_hi(PI_HI, x) // 3 + 1

# --- generic branch and bound -----------------------------------------------------------------------------------------------
def prove(name, bound, boxes, weights, maxn=20000000):
    st, n, maxdepth, t0 = [(b, 0) for b in boxes], 0, 0, time.time()
    while st:
        b, dep = st.pop(); n += 1; maxdepth = max(maxdepth, dep)
        r = bound(b)
        if r is True: continue
        # r = list of weights for the choice of the variable that is divided
        w = [weights[i](b) * (b[2 * i + 1] - b[2 * i]) * 1.0 for i in range(len(weights))] if r is None else r
        k = max(range(len(w)), key=lambda i: w[i])
        lo, hi = b[2 * k], b[2 * k + 1]; c = (lo + hi) >> 1
        if not (lo < c < hi) or dep > 90 or n > maxn:
            print(name, "FAILED at", [x / ONE for x in b]); return False
        st.append((b[:2 * k] + (lo, c) + b[2 * k + 2:], dep + 1)); st.append((b[:2 * k] + (c, hi) + b[2 * k + 2:], dep + 1))
    print("%s: proved, %d boxes, depth %d, %.1f s" % (name, n, maxdepth, time.time() - t0)); sys.stdout.flush(); return True

def finish(value, grad, box, rhs_lo):
    """value(m,V,t) = upper bound of F at a point; grad = list of (lo,hi); True if F < rhs on the box, otherwise list of weights"""
    pt, add, w = [], 0, []
    for i, (lo, hi) in enumerate(grad):
        a, b = box[2 * i], box[2 * i + 1]
        if lo >= 0: pt.append(b); w.append(float(hi) * (b - a) * 0.5)
        elif hi <= 0: pt.append(a); w.append(float(-lo) * (b - a) * 0.5)
        else:
            c = (a + b) >> 1; g = max(-lo, hi); r = max(c - a, b - c)
            pt.append(c); add += mul_hi(g, r); w.append(float(g) * (b - a))
    if value(*pt) + add < rhs_lo: return True
    return w

# --- (9.11) on 1.2 <= D <= 3, 0 <= V <= 20 -----------------------------------------------------------------------------------
_cache = {}
def lamdata(D2):
    if D2 not in _cache:
        l = lam_lo(D2); _cache[D2] = (l, crit_bounds(l))
    return _cache[D2]
def bound911(b):
    D1, D2, m1, m2, V1, V2, t1, t2 = b
    if mul_lo(m1, m1) > mul_hi(D2, D2) - ONE: return True             # outside of the domain 1+m^2 <= D^2
    l, c = lamdata(D2); T = PI3_lo(D1 - ONE); s1, s2 = ONE - t2, ONE - t1
    W1, W2 = V1 + m1, V2 + m2
    # monotone bound
    if Theta_hi(m2, l, c) + Psi_hi(V2, t2) - Psi_lo(W1, s1) - mul_lo(mul_lo(l, mul_lo(t1, t1)), W1) < T: return True
    # gradient
    lt1, lt2 = mul_lo(l, mul_lo(t1, t1)), mul_hi(l, mul_hi(t2, t2))
    qWlo, qWhi = q_lo(W2, s1), q_hi(W1, s2)
    Tm_lo, Tm_hi = min(l, div_lo(ONE, ONE + mul_hi(m2, m2))), min(l, div_hi(ONE, ONE + mul_lo(m1, m1)))
    gm = (Tm_lo - qWhi - lt2, Tm_hi - qWlo - lt1)
    gV = (q_lo(V2, t1) - qWhi - lt2, q_hi(V1, t2) - qWlo - lt1)
    gt = (p_lo(V1, t2) + p_lo(W1, s2) - 2 * mul_hi(mul_hi(l, t2), W2) - 2, p_hi(V2, t1) + p_hi(W2, s1) - 2 * mul_lo(mul_lo(l, t1), W1) + 2)
    val = lambda m, V, t: Theta_hi(m, l, c) + Psi_hi(V, t) - Psi_lo(V + m, ONE - t) - mul_lo(mul_lo(l, mul_lo(t, t)), V + m)
    w = finish(val, (gm, gV, gt), b[2:], T)
    if w is True: return True
    # weight of D: change of the right side plus change of lam times (t^2 W)
    wD = 1.05 * float(D2 - D1) * ONE + float(lam_hi(D1) - l) * (t2 / ONE * t2 / ONE * W2 / ONE + 1.0) * ONE
    return [wD] + w

# --- 2*Phi(0) < (pi/3)(D-1) -------------------------------------------------------------------------------------------------
def bound_phi0(b):
    D1, D2 = b; l, c = lamdata(D2)
    return True if 2 * Theta_hi(0, l, c) < PI3_lo(D1 - ONE) else None
# --- (H): 1/20 + pi^2/(80*lam) < (pi/3)(D-1) ---------------------------------------------------------------------------------
def bound_H(b):
    D1, D2 = b; l, _ = lamdata(D2)
    return True if div_hi(ONE, 20 * ONE) + div_hi(mul_hi(PI_HI, PI_HI), 80 * l) < PI3_lo(D1 - ONE) else None

# --- (9.12): S < (pi/3)(sqrt(1+m^2)-1) for V <= 10 without the corner --------------------------------------------------------
def rr_lo(m): return sq_lo(ONE + mul_lo(m, m)) - ONE
def rr_hi(m): return sq_hi(ONE + mul_hi(m, m)) - ONE
def bound912(b):
    m1, m2, V1, V2, t1, t2 = b; s1, s2 = ONE - t2, ONE - t1; W1, W2 = V1 + m1, V2 + m2
    if at_hi(m2) + Psi_hi(V2, t2) - Psi_lo(W1, s1) - mul_lo(mul_lo(t1, t1), W1) - PI3_lo(rr_lo(m1)) < 0: return True
    tt1, tt2 = mul_lo(t1, t1), mul_hi(t2, t2); qWlo, qWhi = q_lo(W2, s1), q_hi(W1, s2)
    # d/dm of (pi/3) sqrt(1+m^2) = (pi/3) m/sqrt(1+m^2), increasing
    dlo, dhi = PI3_lo(div_lo(m1, rr_hi(m1) + ONE)), PI3_hi(div_hi(m2, rr_lo(m2) + ONE))
    gm = (div_lo(ONE, ONE + mul_hi(m2, m2)) - qWhi - tt2 - dhi, div_hi(ONE, ONE + mul_lo(m1, m1)) - qWlo - tt1 - dlo)
    gV = (q_lo(V2, t1) - qWhi - tt2, q_hi(V1, t2) - qWlo - tt1)
    gt = (p_lo(V1, t2) + p_lo(W1, s2) - 2 * mul_hi(t2, W2), p_hi(V2, t1) + p_hi(W2, s1) - 2 * mul_lo(t1, W1))
    val = lambda m, V, t: at_hi(m) + Psi_hi(V, t) - Psi_lo(V + m, ONE - t) - mul_lo(mul_lo(t, t), V + m) - PI3_lo(rr_lo(m))
    return finish(val, (gm, gV, gt), b, 0)

# --- Lemma 9.3(a): Lambda > 0, i.e. -Lambda < 0 ------------------------------------------------------------------------------
def boundLam(b):
    V1, V2, t1, t2 = b; s1, s2 = ONE - t2, ONE - t1
    if Psi_hi(V2, t2) - Psi_lo(V1, s1) - at_lo(mul_lo(mul_lo(t1, t1), V1)) < 0: return True
    z1, z2 = mul_lo(mul_lo(t1, t1), V1), mul_hi(mul_hi(t2, t2), V2)
    dAlo, dAhi = div_lo(ONE, ONE + mul_hi(z2, z2)), div_hi(ONE, ONE + mul_lo(z1, z1))
    LV = (mul_lo(mul_lo(t1, t1), dAlo) + q_lo(V2, s1) - q_hi(V1, t2), mul_hi(mul_hi(t2, t2), dAhi) + q_hi(V1, s2) - q_lo(V2, t1))
    Lt = (2 * mul_lo(mul_lo(t1, V1), dAlo) - p_hi(V2, s1) - p_hi(V2, t1), 2 * mul_hi(mul_hi(t2, V2), dAhi) - p_lo(V1, s2) - p_lo(V1, t2))
    neg = lambda g: (-g[1], -g[0])
    val = lambda V, t: Psi_hi(V, t) - Psi_lo(V, ONE - t) - at_lo(mul_lo(mul_lo(t, t), V))
    return finish(val, (neg(LV), neg(Lt)), b, 0)

def Q(a, b=1): return a * ONE // b                      # used with dyadic numbers only, except where stated
if __name__ == "__main__":
    ok = True
    print("pi in [%.17g, %.17g];  arctan(1), arctan(20) = %.15f %.15f" % (PI_LO / ONE, PI_HI / ONE, at_lo(ONE) / ONE, at_lo(20 * ONE) / ONE))
    D12 = 12 * ONE // 10                                # rounded down: 1.2-2^-60 < D12 <= 1.2
    l = lam_lo(D12 + 1); print("lambda(1.2) >= %.12f: %s" % (l / ONE, "proved > 1" if l > ONE else "FAILED")); ok &= l > ONE
    print("lambda(3) in [%.12f, %.12f]" % (lam_lo(3 * ONE) / ONE, lam_hi(3 * ONE) / ONE))
    # D-range: start with D12 (not exactly dyadic with few bits, but an exact integer), then [D12, 1.25], [1.25, 1.5], [1.5, 2], [2, 3]
    Ds = [(D12, Q(5, 4)), (Q(5, 4), Q(3, 2)), (Q(3, 2), Q(2)), (Q(2), Q(3))]
    ok &= prove("(Phi0) 2 Phi(0) < (pi/3)(D-1), 1.2 <= D <= 3", bound_phi0, list(Ds), [lambda b: 1])
    ok &= prove("(H) hand bound for V >= 20, 1.2 <= D <= 3", bound_H, list(Ds), [lambda b: 1])
    ok &= prove("(Lam) Lemma 9.3(a), 1/2 <= t <= 0.9, 3/64 <= V <= 0.9", boundLam, [(Q(3, 64), 9 * ONE // 10 + 1, Q(1, 2), 9 * ONE // 10 + 1)], [lambda b: 1] * 2)
    ok &= prove("(9.12) V <= 10, 0 <= m <= 85/128, without the corner", bound912,
                [(0, Q(1, 64), Q(3, 32), Q(10), 0, ONE), (Q(1, 64), Q(85, 128), 0, Q(10), 0, ONE)], [lambda b: 1] * 3)
    ok &= prove("(9.11) V <= 20, 1.2 <= D <= 3, 0 <= m <= sqrt(D^2-1)", bound911, [(d1, d2, 0, Q(3), 0, Q(20), 0, ONE) for d1, d2 in Ds], [lambda b: 1] * 4)
    print("ALL PROVED" if ok else "NOT PROVED")
