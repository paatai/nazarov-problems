# Curated by Paata Ivanisvili
# Paper audit 1: exact test of Theorem 1.3(i) for n = 1, K = (0,1), B = K \ A a finite union of intervals [p_i,q_i].
#
# Condition (5.1) at x, core side to the right:   nu(B n [y,x)) + nu([x,z])^delta <= 1   for all y <= x <= z and all log-concave nu on [y,z].
# (a) By Theorem 2.1 of the paper (extreme points) it is enough to take nu with density ~ e^{sr} on [y,z].
# (b) With T = int_y^z e^{sr}, b = int_{B n [y,x)} e^{sr} the condition reads  b <= T - P^delta T^{1-delta}, P = int_x^z e^{sr}.  The right side
#     decreases in P for fixed int_y^x (see the proof of Lemma 4.1 of the paper), so z = 1 is the worst choice.
# (c) If y moves to the left, the condition gets worse inside B and better inside A; so the worst y are the left end points p_j of B.
# (d) For x in a component (e,f) of A the numbers b, T do not depend on x, and the condition is  int_x^1 e^{sr} dr <= T (1-b/T)^{1/delta},
#     that is x >= x_j(s) with an EXPLICIT function x_j(s).
# So the part of the sharp-core of A in (e,f) is the interval [c,d], c = max(e, sup_{j,s} x_j(s)), and d is given by reflection.
# No grid is used in the set, in x, y or z.  The supremum over s in R is computed by sampling and local refinement.  EVERY sampled s gives a true
# restriction, so the computed core contains the true one, and the computed quotient mu(A)/mu(core)^delta is a LOWER bound for the true one.
import numpy as np
S0 = np.concatenate([-np.logspace(4.5, -3, 260), [0.0], np.logspace(-3, 4.5, 260)])

def log1mprod(le, lb, delta):
    """log(1-(1-eps)(1-beta)^{1/delta}) from le = log eps, lb = log beta, without underflow"""
    le, lb = np.broadcast_arrays(np.minimum(le, 0.0), np.minimum(lb, 0.0))
    small = np.maximum(le, lb) < -25                              # relative error below e^{-24}
    with np.errstate(divide='ignore', invalid='ignore', over='ignore', under='ignore'):
        big = np.log(-np.expm1(np.log1p(-np.exp(le))+np.log1p(-np.exp(lb))/delta))
    return np.where(small, np.logaddexp(le, lb-np.log(delta)), big)

def xj(s, y, Bs, e, delta):
    """x_j(s) for y = left end point, Bs = intervals of B in [y,e), vectorized in s"""
    s = np.asarray(s, float); out = np.empty_like(s)
    z = s == 0
    b0 = sum(q-p for p, q in Bs)
    out[z] = 1-(1-y)*(1-b0/(1-y))**(1/delta)
    n = s < 0; t = -s[n]                                   # masses divided by e^{sy}: positive sums, no cancellation
    lm = lambda a, b: -t*(a-y)+np.log(-np.expm1(-t*(b-a)))   # logarithms: no underflow for large |s|
    if t.size:
        cuts = [(q, Bs[i+1][0] if i+1 < len(Bs) else 1.0) for i, (p, q) in enumerate(Bs)]     # A-part of [y,1)
        lT = np.log(-np.expm1(-t*(1-y)))
        lA = np.logaddexp.reduce([lm(a, b) for a, b in cuts], axis=0)
        # t*V = t*int_x^1 = T' (1-b/T)^{1/delta};  e^{-t(x-y)} = e^{-t(1-y)} + t V
        out[n] = y - np.logaddexp(-t*(1-y), lT+(lA-lT)/delta)/t
    p_ = s > 0; t = s[p_]
    if t.size:
        lT = np.log(-np.expm1(-t*(1-y)))                       # masses divided by e^{s}
        lb = np.logaddexp.reduce([-t*(1-q)+np.log(-np.expm1(-t*(q-p))) for p, q in Bs], axis=0)-lT
        out[p_] = 1 + log1mprod(-t*(1-y), lb, delta)/t
    return out

def left_threshold(Bl, e, delta, refine=True):
    """smallest x >= e that satisfies the condition with the core side to the right; Bl = intervals of B to the left of e"""
    best = e
    for j in range(len(Bl)):
        y = Bl[j][0]; Bs = Bl[j:]
        best = max(best, y+(Bs[0][1]-y)/delta)             # limit s -> -infinity
        v = xj(S0, y, Bs, e, delta); v = np.where(np.isfinite(v), v, -1.0); k = int(np.argmax(v)); best = max(best, v[k])
        if refine and 0 < k < len(S0)-1:
            lo, hi = S0[k-1], S0[k+1]
            for _ in range(6):
                g = np.linspace(lo, hi, 21); w = xj(g, y, Bs, e, delta); w = np.where(np.isfinite(w), w, -1.0); i = int(np.argmax(w)); best = max(best, w[i])
                lo, hi = g[max(i-1, 0)], g[min(i+1, 20)]
    return best

def core(B, delta, refine=True):
    """intervals of the sharp-core of A = (0,1) \\ union B; B sorted list of (p,q)"""
    ends = [0.0]+[x for iv in B for x in iv]+[1.0]; out = []
    R = [(1-q, 1-p) for p, q in reversed(B)]
    for k in range(0, len(ends), 2):
        e, f = ends[k], ends[k+1]
        if f-e <= 0: continue
        c = left_threshold(B[:k//2], e, delta, refine) if k else e
        if c > f: continue
        d = 1-left_threshold(R[:len(B)-k//2], 1-f, delta, refine) if k//2 < len(B) else f
        if c <= d: out.append((max(c, e), min(d, f)))
    return out

class Mu:
    """density ~ exp(min_i (a_i + s_i r)) on (0,1): log-concave; exact masses through the breakpoints"""
    def __init__(self, lines):
        self.L = lines; pts = {0.0, 1.0}
        for i in range(len(lines)):
            for j in range(i):
                (a, s), (b, t) = lines[i], lines[j]
                if s != t:
                    r = (b-a)/(s-t)
                    if 0 < r < 1: pts.add(r)
        self.P = sorted(pts); self.Z = 1.0; self.Z = self.mass(0.0, 1.0)
    def mass(self, a, b):
        tot = 0.0
        for l, r in zip(self.P, self.P[1:]):
            l, r = max(l, a), min(r, b)
            if r <= l: continue
            m = 0.5*(l+r); al, s = min(self.L, key=lambda t: t[0]+t[1]*m)
            tot += np.exp(al)*(np.exp(s*r)-np.exp(s*l))/s if abs(s*(r-l)) > 1e-9 else np.exp(al+s*m)*(r-l)
        return tot/self.Z

def quotient(B, delta, mu, refine=True):
    c = core(B, delta, refine); mc = sum(mu.mass(a, b) for a, b in c)
    if mc <= 0: return np.inf, c
    return (1-sum(mu.mass(p, q) for p, q in B))/mc**delta, c
