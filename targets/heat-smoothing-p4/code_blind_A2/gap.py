# Curated by Paata Ivanisvili
"""Exact proof (rational arithmetic) that in the windows (d,d+2), d = 3,...,8, the best dimension-free constant is strictly smaller than the best constant for
functions of one variable.  For each window: a polynomial f on some R^m with R(f) = q2 < q1, and E g^3 L g > q1 E g^4 for all g != 0 in V_[d,d+2](R).
Examples: d = 3 on R^2; d >= 4: f = Y_l(x) (P_n + a P_{n+1})(|x|^2/2), Y_l harmonic of degree l, P_n monic Laguerre polynomials with parameter m/2-1+l; the factor E Y_l^4 on the sphere cancels."""
from fractions import Fraction as Fr
from itertools import product
from upper_bounds import ratio, He, gm

def pm(a, b): return [sum(a[i] * b[n - i] for i in range(max(0, n - len(b) + 1), min(n, len(a) - 1) + 1)) for n in range(len(a) + len(b) - 1)]
def example(m, l, n, a):
    be = Fr(m, 2) - 1 + l                                       # Laguerre parameter
    def P(N):
        x, y = [Fr(1)], [-(be + 1), Fr(1)]
        if N == 0: return x
        for k in range(1, N):
            c = [Fr(0)] + y
            for i, v in enumerate(y): c[i] -= (2 * k + be + 1) * v
            for i, v in enumerate(x): c[i] -= k * (k + be) * v
            x, y = y, c
        return y
    g, h = P(n), P(n + 1); f = [Fr(a) * v for v in h]; Lf = [(2 * n + 2 + l) * v for v in f]
    for i, v in enumerate(g): f[i] += v; Lf[i] += (2 * n + l) * v
    sh = Fr(m, 2) + 2 * l                                       # |Y_l|^4 = s^{2l} * angular factor, s ~ Gamma(m/2)
    mom = [Fr(1)]
    for k in range(4 * len(f)): mom.append(mom[-1] * (sh + k))
    ev = lambda z: sum(v * mom[i] for i, v in enumerate(z)); f3 = pm(f, pm(f, f)); return ev(pm(f3, Lf)) / ev(pm(f3, f))

# ---- Sturm
def strip(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def rem(a, b):
    a, b = strip(a), strip(b)
    while len(a) >= len(b):
        k = a[-1] / b[-1]; s = len(a) - len(b); a = strip([x - (k * b[i - s] if i >= s else 0) for i, x in enumerate(a)][:-1])
        if not a: break
    return a
def roots(p):
    p = strip(p); ch = [p, strip([i * x for i, x in enumerate(p)][1:])]
    while len(ch[-1]) > 1:
        r = rem(ch[-2], ch[-1])
        if not r: break
        ch.append([-x for x in r])
    def V(sg):
        v = [c[-1] * sg ** (len(c) - 1) for c in ch]; return sum(1 for x, y in zip(v, v[1:]) if x * y < 0)
    return V(-1) - V(1)
def line_bound(d, q1):
    H = [He(d), He(d + 1), He(d + 2)]; lev = [d, d + 1, d + 2]; T = {}
    def E4(k):
        k = tuple(sorted(k))
        if k not in T:
            r = {0: Fr(1)}
            for z in k:
                s = {}
                for e, v in r.items():
                    for e2, v2 in H[z].items(): s[e + e2] = s.get(e + e2, 0) + v * v2
                r = s
            T[k] = sum(v * gm(e) for e, v in r.items())
        return T[k]
    F = {}
    for k in product(range(3), repeat=4):
        e = (k.count(0), k.count(1), k.count(2)); F[e] = F.get(e, 0) + (Fr(sum(lev[z] for z in k), 4) - q1) * E4(k)
    assert all(v == 0 for e, v in F.items() if e[1] % 2)
    A = [F.get((4 - j, 0, j), Fr(0)) for j in range(5)]; B = [F.get((2 - j, 2, j), Fr(0)) for j in range(3)]; C = F[(0, 4, 0)]
    return roots(A) == 0 and A[0] > 0 and A[4] > 0 and B[1] ** 2 < 4 * B[0] * B[2] and B[0] > 0 and C > 0

if __name__ == '__main__':
    import numpy as np
    from scipy.optimize import minimize
    # d = 3: f in span{He_3(x), He_1(x)He_2(y), He_5(x), He_3(x)He_2(y), He_1(x)He_4(y)}; coefficients found numerically, then fixed as rationals
    idx = [(3, 0), (1, 2), (5, 0), (3, 2), (1, 4)]
    def num(c): return float(ratio(dict(zip(idx, [Fr(float(x)).limit_denominator(10 ** 6) for x in [1] + list(c)]))))
    best = min((minimize(num, x0, method='Nelder-Mead', options={'maxiter': 260, 'xatol': 1e-5, 'fatol': 1e-9}) for x0 in ([.3, -.04, -.03, .0], [1.2, -.03, -.03, -.01], [-1, -.03, .03, .01])), key=lambda r: r.fun)
    c3 = [Fr(1)] + [Fr(int(round(x * 2000)), 2000) for x in best.x]
    res = [(3, 2, 'coefficients of He_30, He_12, He_50, He_32, He_14: ' + ', '.join(map(str, c3)), ratio(dict(zip(idx, c3))), Fr(2590, 1000))]
    for d, m, l, q1 in ((4, 4, 0, '3.41'), (5, 6, 1, '4.25'), (6, 9, 0, '5.1'), (7, 16, 1, '5.95'), (8, 16, 0, '6.8')):
        n = (d - l) // 2; a = min((Fr(-k, 1000) for k in range(5, 150)), key=lambda a: example(m, l, n, a))
        res.append((d, m, 'l = %d, n = %d, a = %s' % (l, n, a), example(m, l, n, a), Fr(q1)))
    for d, m, t, q2, q1 in res:
        print('window (%d,%d): example on R^%d (%s): q2 = %s = %.6f;  line: E g^3 L g > %s E g^4 for all g: %s;  q2 < q1: %s' % (d, d + 2, m, t, q2 if len(str(q2)) < 60 else '(exact fraction, %d digits)' % len(str(q2)), float(q2), q1, line_bound(d, q1), q2 < q1), flush=True)
