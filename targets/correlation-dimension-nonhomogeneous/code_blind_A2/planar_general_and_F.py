"""Checks for Theorem E' (different ratios, rotation numbers 1 and -2) and for the averaging estimate in Prop. F."""
import math, itertools
import numpy as np
from collections import defaultdict
from scipy.optimize import brentq

gam = 1.0
lam = [1/5, 1/7]; k = [1, -2]; t = [0j, 1+0j]
def fw(u):
    """f_u(z) = L e^{i K gam} z + b"""
    L, K, b = 1.0, 0, 0j
    for i in u: b += L*np.exp(1j*K*gam)*t[i]; L *= lam[i]; K += k[i]
    return L, K, b
def weights_from_P(P, lam, q):
    T = brentq(lambda T: sum((Pi*l**T)**(1/q) for Pi, l in zip(P, lam))-1, 0, 200)
    return [(Pi*l**T)**(1/q) for Pi, l in zip(P, lam)], T
print("Lemma on tilted weights, random tests (tau recovered = T):", end=" ")
rng = np.random.default_rng(0); ok = True
np.seterr(over='ignore')
for _ in range(200):
    n = rng.integers(2, 5); P = rng.dirichlet(np.ones(n)); l = rng.uniform(.02, .9, n); q = rng.uniform(1.05, 6)
    p, T = weights_from_P(P, l, q)
    tau = brentq(lambda x: sum(pi**q*li**(-x) for pi, li in zip(p, l))-1, 0, 500)
    ok &= abs(sum(p)-1) < 1e-9 and abs(tau-T) < 1e-7*max(1, T)
print(ok)

q = 2; P = [2/3, 1/3]                                     # sum P_i k_i = 0
p, T0 = weights_from_P(P, lam, q)
print("E': q=2 weights %.5f %.5f, D_2(mu)=%.5f" % (*p, T0/(q-1)))
u, v = (0, 0, 1), (1, 0, 0)
d = fw(u)[2]-fw(v)[2]
e0 = 1j*d/abs(d)
pr = lambda z, e: (z*np.conj(e)).real                      # <z,e>
# primitive words (first return of the rotation number to 0) up to length Lmax; merged sum
def primitive(Lmax):
    out = []; stack = [((), 0)]
    while stack:
        w, K = stack.pop()
        for i in (0, 1):
            w2, K2 = w+(i,), K+k[i]
            if K2 == 0: out.append(w2)
            elif len(w2) < Lmax: stack.append((w2, K2))
    return out
print("  <b_112,e0> - <b_211,e0> = %.1e, <b_112-b_211, R e0> = %.3f" % (pr(d, e0), pr(d, e0*np.exp(1j*gam))))
Pw = lambda w: math.prod(p[i] for i in w)**q*fw(w)[0]**(-T0)
gain = ((math.prod(p[i] for i in u)*2)**q-2*math.prod(p[i] for i in u)**q)*fw(u)[0]**(-T0)
for Lmax in (3, 9, 15, 21):
    ws = primitive(Lmax); un = sum(map(Pw, ws)); assert u in ws and v in ws
    f = lambda T: sum(math.prod(p[i] for i in w)**q*fw(w)[0]**(-T) for w in ws)+gain*fw(u)[0]**(T0-T)
    print("  words up to length %2d: sum of P_u %.5f (-> 1), after merging 112 and 211 only: %.5f, root/(q-1) = %.5f" % (Lmax, un, un+gain, brentq(lambda T: f(T)-1, 0, 3)))
# the infinite sum: first return probabilities by dynamic programming (steps +1 w.p. 2/3, -2 w.p. 1/3)
def ret(T, n):
    """sum over first-return words of length <= n of p_u^q lam_u^-T"""
    a = [p[i]**q*lam[i]**(-T) for i in (0, 1)]; st = {0: 1.0}; tot = 0
    for _ in range(n):
        new = defaultdict(float)
        for x, m in st.items(): new[x+1] += m*a[0]; new[x-2] += m*a[1]
        tot += new.pop(0, 0.0); st = new
    return tot
F2 = lambda T: ret(T, 1500)+gain*fw(u)[0]**(T0-T)
print("  length <= 1500: sum of P_u %.5f, merged %.5f, bound for D_2^+(Pi_e0 mu): %.5f < D_2(mu) = %.5f" % (ret(T0, 1500), F2(T0), brentq(lambda T: F2(T)-1, .1, T0)/(q-1), T0/(q-1)))

def cylinders(h):
    Z, W, L, K = np.array([0j]), np.array([1.0]), np.array([1.0]), np.array([0]); oz, ow = [], []
    while len(Z):
        nz, nw, nl, nk = [], [], [], []
        for i in (0, 1):
            nz.append(Z+L*np.exp(1j*K*gam)*t[i]); nw.append(W*p[i]); nl.append(L*lam[i]); nk.append(K+k[i])
        Z, W, L, K = map(np.concatenate, (nz, nw, nl, nk)); dn = L <= h
        oz.append(Z[dn]); ow.append(W[dn]); Z, W, L, K = Z[~dn], W[~dn], L[~dn], K[~dn]
    return np.concatenate(oz), np.concatenate(ow)
Z, W = cylinders(6.0**-13)
def I2(x, w, r):
    o = np.argsort(x, kind='stable'); x, w = x[o], w[o]; cs = np.concatenate([[0], np.cumsum(w)])
    return float(np.dot(w, cs[np.searchsorted(x, x+r, side='right')]-cs[np.searchsorted(x, x-r, side='left')]))
print("  direct, %d cylinders" % len(Z))
for name, e in (("e0", e0), ("R_gam e0", e0*np.exp(1j*gam)), ("generic", np.exp(0.3j))):
    v = [I2(pr(Z, e), W, 6.0**-j) for j in range(1, 12, 3)]
    print("   %-9s exponents over 3 levels: %s" % (name, [round(math.log(a/b)/(3*math.log(6)), 4) for a, b in zip(v, v[1:])]))

print("Prop F: average over t in [1,e^beta] of C_{nu_t}(r) against r^min(D,1)")
def cyl1(maps, wts, h):
    X, Wt, L = np.array([0.0]), np.array([1.0]), np.array([1.0]); ox, ow = [], []
    while len(X):
        a, b, c = [], [], []
        for (l, s), pp in zip(maps, wts): a.append(X+L*s); b.append(Wt*pp); c.append(L*l)
        X, Wt, L = map(np.concatenate, (a, b, c)); dn = L <= h*(1+1e-12)
        ox.append(X[dn]); ow.append(Wt[dn]); X, Wt, L = X[~dn], Wt[~dn], L[~dn]
    return np.concatenate(ox), np.concatenate(ow)
for (m1, w1, m2, w2, lab) in (([(1/4, 0), (1/16, 15/16)], (.5, .5), [(1/8, 0), (1/8, 7/8)], (.5, .5), "1/4,1/16 | 1/8,1/8"),
                              ([(1/3, 0), (1/3, 2/3), (1/4, 3/8)], (.475, .475, .05), [(1/3, 0), (1/3, 2/3)], (.5, .5), "Theorem 1 example")):
    tq = lambda ps, ls: brentq(lambda x: sum(a*a*b**(-x) for a, b in zip(ps, ls))-1, 0, 9)
    D = tq(w1, [m[0] for m in m1])+tq(w2, [m[0] for m in m2]); d1 = min(D, 1)
    beta = max(-math.log(m[0]) for m in m1+m2)
    h = 2.0**-10
    X1, W1 = cyl1(m1, w1, h); X2, W2 = cyl1(m2, w2, h)
    ts = np.exp((np.arange(60)+.5)/60*beta)
    print("  %s: D=%.4f" % (lab, D), end=" ")
    for j in (3, 5, 7):
        r = 2.0**-j
        vals = [I2((X1[:, None]+tt*X2[None, :]).ravel(), (W1[:, None]*W2[None, :]).ravel(), r) for tt in ts]
        print("| r=2^-%d avg/r^min(D,1)=%.3f, sup/avg=%.2f" % (j, np.mean(vals)*beta/r**d1, max(vals)/(np.mean(vals)*beta)), end=" ")
    print()
