"""For the record (written after the report was final): test of the second kernel of order 14, blind_reconstruction_A5.md, Section 2.
Only the 91 numbers in code_blind_A5/form14.json are read.  L = sum_k (D/(PQ))^k sum beta_k(u,v) e(u,v), H = 15/2, B = VL.
(1) exact: the sum of B over the three vertices is 26 p_14 (monomials with integer and half-integer exponents).
(2) signs in ball arithmetic: with binomial expansion of (C^2-4)^k the coefficient of C^n in B has the Fourier transform
    m_n = tau sum_k sum_i beta_k(u,v) binom(k,i) (-4)^(k-i)/(n-2i)! Im[Gamma(x_n-i+v-i eta)Gamma(x_n-i+u+i eta)]/Gamma(u+v-1), x_n = (n-1)/2, eta = tau/2.
    m_n > 0 is certified at every point of a grid in (n,eta).  This is a test on a grid, not a proof for all eta."""
import json, os, time
from fractions import Fraction as Fr
from math import comb
from flint import arb, acb, fmpq, ctx
ctx.prec = 700; t0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); H = Fr(15, 2)
beta = {(k, Fr(u), Fr(v)): Fr(b) for k, u, v, b in json.load(open(os.path.join(HERE, '..', 'code_blind_A5', 'form14.json')))}
def add(D, m, c):
    x = D.get(m, 0)+c
    if x: D[m] = x
    else: D.pop(m, None)
L = {}
for (k, u, v), b in beta.items():
    E = {(u-H, v-H, 1-u-v): b}
    for _ in range(k):                                      # D/(PQ) = P/Q+Q/P+R^2/(PQ)-2-2R/Q-2R/P
        N = {}
        for (x, y, z), w in E.items():
            for (i, j, l), m in (((1, -1, 0), 1), ((-1, 1, 0), 1), ((-1, -1, 2), 1), ((0, 0, 0), -2), ((0, -1, 1), -2), ((-1, 0, 1), -2)): add(N, (x+i, y+j, z+l), m*w)
        E = N
    for (x, y, z), w in E.items(): add(L, (x, y, z), w); add(L, (y, x, z), -w)
B = {}
for (a, b, c), x in L.items(): add(B, (a, b, c), (a-b)*x); add(B, (a+1, b, c-1), c*x); add(B, (a, b+1, c-1), -c*x)
S, T = {}, {}
for (a, b, c), x in B.items(): add(S, (a, b, c), x); add(S, (a, c, b), x); add(S, (c, a, b), x)
for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
    for w, sg in ((i, 1), (j, 1), (k, -1)):
        m = [Fr(0)]*3; m[i] -= H; m[j] -= H; m[w] += 1; add(T, tuple(m), Fr(sg, 2))
assert set(S) == set(T) and {S[m]/T[m] for m in T} == {Fr(26)}
print('(1) vertex sum = 26 p_14, %d coefficients, %d monomials in B' % (len(beta), len(B)))
A = lambda x: arb(fmpq(Fr(x).numerator, Fr(x).denominator))
ns = list(range(0, 80))+[90, 101, 128, 200, 333, 1000, 5001]; etas = [Fr(1, 1000), Fr(1, 50), Fr(1, 10)]+[Fr(j, 4) for j in range(1, 60)]+[Fr(j) for j in range(15, 60, 3)]+[Fr(100), Fr(300), Fr(2000)]
low = None; bad = 0
rg = {(u, v): (0 if (u+v-1).denominator == 1 and u+v-1 <= 0 else A(u+v-1).rgamma()) for k, u, v in beta}
for n in ns:
    xn = Fr(n-1, 2)
    for eta in etas:
        e_ = A(eta); G = {}
        def g(t):
            if t not in G: G[t] = acb(A(xn+t), e_).gamma()
            return G[t]
        s = arb(0); f = [arb(1), arb(n*(n-1)), arb(n*(n-1)*(n-2)*(n-3))]          # n!/(n-2i)!
        for (k, u, v), b in beta.items():
            r = rg[(u, v)]
            if type(r) is int: continue
            for i in range(k+1): s += A(b*comb(k, i)*Fr(-4)**(k-i))*f[i]*r*(g(v-i).conjugate()*g(u-i)).imag
        z2 = A(xn*xn+eta*eta); ratio = s/(e_*abs(acb(A(xn), e_).gamma())**2*(1+z2)**(arb(13)/4))*(arb(13)/2).gamma()   # normalized size
        if not s > 0: bad += 1; print('   not positive at', n, eta, s)
        lo = float(ratio.mid()); low = min(low, (lo, n, float(eta))) if low else (lo, n, float(eta))
print('(2) %d points (n,eta), n in 0..79 and up to 5001, 0.001 <= eta <= 2000: m_n > 0 certified at all points: %s; smallest normalized value %.3f at n=%d, eta=%g  [%.0f s]' % (len(ns)*len(etas), bad == 0, low[0], low[1], low[2], time.time()-t0))
