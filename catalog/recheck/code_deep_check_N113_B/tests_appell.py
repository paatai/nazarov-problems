# Curated by Paata Ivanisvili
"""High-precision test of the variation identity behind the external input (P) (arXiv:2610.07728v3, eq. for D E_j):
 (d_s + Laplace_theta/2) E_j = -j E_j - 2<B_j,R_j> + sum_i(|W_i|^2 - 2<W_i,V_i> + |V_i|^2/2) + S/2   at an isotropic law.
It is an algebraic identity valid for every law, so it is tested on random discrete isotropic laws in R^2 with random f.
Also: ||P_j|| for explicit one-dimensional log-concave laws against L_j."""
import itertools, random
from math import comb, factorial
from mpmath import mp, mpf, matrix, exp as mexp, sqrt, quad, inf
mp.dps = 60; random.seed(5)
N = 2; ORD = 5
def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if i+j+k+l <= ORD: r[(i+k, j+l)] = r.get((i+k, j+l), 0) + x*y
    return r
def inv(a):
    c = a[(0, 0)]; u = {k: -v/c for k, v in a.items() if k != (0, 0)}; r = {(0, 0): mpf(1)}; p = {(0, 0): mpf(1)}
    for _ in range(ORD):
        p = mul(p, u)
        for k, v in p.items(): r[k] = r.get(k, 0) + v
    return {k: v/c for k, v in r.items()}
def tens(co, j):                  # derivative tensor of order j from Taylor coefficients
    return {I: co.get((I.count(0), I.count(1)), mpf(0))*factorial(I.count(0))*factorial(I.count(1)) for I in itertools.product(range(N), repeat=j)}
def data(pts, w, f, th, s):
    W = [wi*mexp(th[0]*x[0]+th[1]*x[1]-s*(x[0]**2+x[1]**2)/2) for wi, x in zip(w, pts)]
    M, F = {}, {}
    for a in range(ORD+1):
        for b in range(ORD+1-a):
            c = [Wi*x[0]**a*x[1]**b/(factorial(a)*factorial(b)) for Wi, x in zip(W, pts)]
            M[(a, b)] = sum(c); F[(a, b)] = sum(ci*fi for ci, fi in zip(c, f))
    # log M series for cumulants
    m0 = M[(0, 0)]; u = {k: v/m0 for k, v in M.items() if k != (0, 0)}; lg = {}; p = {(0, 0): mpf(1)}
    for r in range(1, ORD+1):
        p = mul(p, u)
        for k, v in p.items(): lg[k] = lg.get(k, 0) + v*(-1)**(r+1)/r
    return mul(F, inv(M)), lg
def energy(pts, w, f, th, s, j):
    co, lg = data(pts, w, f, th, s); B = tens(co, j); S = tens(lg, 2); d = S[(0, 0)]*S[(1, 1)]-S[(0, 1)]**2
    Q = {(0, 0): S[(1, 1)]/d, (1, 1): S[(0, 0)]/d, (0, 1): -S[(0, 1)]/d, (1, 0): -S[(0, 1)]/d}
    t = mpf(0)
    for I in B:
        for K in B:
            q = mpf(1)
            for a, b in zip(I, K): q *= Q[(a, b)]
            t += B[I]*B[K]*q
    return t
def isotropic(m):
    pts = [(mpf(random.uniform(-2, 2)), mpf(random.uniform(-2, 2))) for _ in range(m)]; w = [mpf(random.uniform(.2, 1)) for _ in range(m)]; t = sum(w); w = [x/t for x in w]
    c = [sum(wi*x[k] for wi, x in zip(w, pts)) for k in (0, 1)]; pts = [(x[0]-c[0], x[1]-c[1]) for x in pts]
    a, b, d = (sum(wi*x[i]*x[j] for wi, x in zip(w, pts)) for i, j in ((0, 0), (0, 1), (1, 1)))
    l11 = sqrt(a); l21 = b/l11; l22 = sqrt(d-l21**2)
    return [(x[0]/l11, (x[1]-l21*x[0]/l11)/l22) for x in pts], w
for trial in range(3):
    pts, w = isotropic(9); f = [mpf(random.uniform(-1, 1)) for _ in pts]
    for j in (2, 3):
        h = mpf(10)**-12; z = (mpf(0), mpf(0)); E0 = energy(pts, w, f, z, mpf(0), j)
        ds = (energy(pts, w, f, z, h, j)-energy(pts, w, f, z, -h, j))/(2*h)
        lap = sum(energy(pts, w, f, tuple(h if k == i else mpf(0) for k in (0, 1)), mpf(0), j)+energy(pts, w, f, tuple(-h if k == i else mpf(0) for k in (0, 1)), mpf(0), j)-2*E0 for i in (0, 1))/h**2
        co, lg = data(pts, w, f, z, mpf(0)); B = {r: tens(co, r) for r in range(1, j+2)}; ka = {r: tens(lg, r) for r in range(1, j+2)}
        idx = list(itertools.product(range(N), repeat=j)); T = B[j]
        def R(I):
            t = mpf(0)
            for a in range(2, j+1):
                for J in itertools.combinations(range(j), a):
                    Jc = [q for q in range(j) if q not in J]
                    for m in range(N): t += ka[a+1][tuple(I[q] for q in J)+(m,)]*B[j-a+1][tuple(I[q] for q in Jc)+(m,)]
            return t
        def slot(i, a, I): return sum(ka[3][(I[a], m, i)]*T[I[:a]+(m,)+I[a+1:]] for m in range(N))
        rhs = -j*E0 - 2*sum(T[I]*R(I) for I in idx)
        for i in range(N):
            for I in idx:
                Wi = B[j+1][I+(i,)]; Vi = sum(slot(i, a, I) for a in range(j)); rhs += Wi**2 - 2*Wi*Vi + Vi**2/2
                rhs += sum(slot(i, a, I)**2 for a in range(j))/2
        print("law %d, j=%d: left %s, right %s, difference %s" % (trial, j, mp.nstr(ds+lap/2, 12), mp.nstr(rhs, 12), mp.nstr(ds+lap/2-rhs, 3)))
print("norm of A_j(X) for one-dimensional isotropic log-concave laws (bounds L_3=33, L_4=623.3, L_5=14718):")
mp.dps = 25
def norms(mom):                   # moments E X^k, k<=10
    A = [[mpf(1)]]                # coefficients of A_d by A_d' = d A_{d-1}, mean zero
    for d in range(1, 6):
        c = [mpf(0)]+[d*A[-1][k]/(k+1) for k in range(d)]; c[0] = -sum(c[k]*mom[k] for k in range(1, d+1)); A.append(c)
    return [sqrt(sum(A[d][i]*A[d][k]*mom[i+k] for i in range(d+1) for k in range(d+1))) for d in (3, 4, 5)]
expm = [sum(comb(k, i)*factorial(i)*(-1)**(k-i) for i in range(k+1)) for k in range(11)]
lap_ = [mpf(factorial(k))/2**(mpf(k)/2) if k % 2 == 0 else 0 for k in range(11)]
uni = [mpf(3)**(mpf(k)/2)/(k+1) if k % 2 == 0 else 0 for k in range(11)]
for nm, m in (("exponential", [mpf(x) for x in expm]), ("two-sided exponential", lap_), ("uniform", uni)): print("  %-22s" % nm, [mp.nstr(x, 7) for x in norms(m)])
