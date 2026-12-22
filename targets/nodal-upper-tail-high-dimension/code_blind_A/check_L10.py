# Curated by Paata Ivanisvili
# Numerical test (evidence only) of the dual functions in Lemma 10 (one ball), Bargmann-Fock field with covariance exp(-|x-y|^2/2), m = 1, 2.
# For clusters X of k points and polynomials lam_x with lam_x(x') = delta, the functions
#   G^0 = e^{-|z-x|^2/2} lam_x^2, G^j = (z_j-x_j) G^0, hatG^0 = G^0 - 2 sum_j d_j lam_x(x) G^j, hatG^j = G^j
# should be dual to the values and gradients at X, and det Cov(F(x), grad F(x))_{x in X} >= prod ||hatG||^{-2}.
# Norm in the Cameron-Martin space: || e^{-|z-x|^2/2} (z-x)^b ||^2 = b!, orthogonal for different b.
import itertools, random
from mpmath import mp, mpf, matrix, exp, log, factorial, lu_solve, det
mp.dps = 80
random.seed(5)

def monos(m, deg):
    return [a for a in itertools.product(range(deg+1), repeat=m) if sum(a) <= deg]

def lagrange(X, m, deg):
    # minimal-norm polynomials (monomial coefficients about the origin) with lam_x(x') = delta
    A = monos(m, deg); k = len(X)
    V = matrix(k, len(A))
    for i, x in enumerate(X):
        for j, a in enumerate(A):
            v = mpf(1)
            for d in range(m): v *= x[d]**a[d]
            V[i, j] = v
    M = V*V.T; out = []
    for i in range(k):
        e = matrix(k, 1); e[i] = 1
        c = V.T*lu_solve(M, e)
        out.append({A[j]: c[j] for j in range(len(A))})
    return out

def mul(p, q):
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            s = tuple(i+j for i, j in zip(a, b)); r[s] = r.get(s, mpf(0)) + u*v
    return r

def shift(p, x, m):
    # coefficients about x
    r = {}
    for a, u in p.items():
        t = {tuple([0]*m): u}
        for d in range(m):
            e = tuple(1 if i == d else 0 for i in range(m)); lin = {tuple([0]*m): x[d], e: mpf(1)}
            for _ in range(a[d]): t = mul(t, lin)
        for b, v in t.items(): r[b] = r.get(b, mpf(0)) + v
    return r

def nrm2(p):
    s = mpf(0)
    for b, v in p.items():
        f = mpf(1)
        for i in b: f *= factorial(i)
        s += f*v*v
    return s

def jet(p, x, y, m):
    # value and gradient at y of e^{-|z-x|^2/2} p(z-x)
    w = [y[d]-x[d] for d in range(m)]; E = exp(-sum(t*t for t in w)/2)
    val = mpf(0); gr = [mpf(0)]*m
    for b, v in p.items():
        mon = v
        for d in range(m): mon *= w[d]**b[d]
        val += mon
        for d in range(m):
            if b[d] > 0:
                g = v*b[d]
                for i in range(m): g *= w[i]**(b[i]-(1 if i == d else 0))
                gr[d] += g
    return [E*val] + [E*(gr[d]-w[d]*val) for d in range(m)]

def cov(X, m):
    k = len(X); n = (m+1)*k; S = matrix(n, n)
    for i, x in enumerate(X):
        for j, y in enumerate(X):
            w = [x[d]-y[d] for d in range(m)]; E = exp(-sum(t*t for t in w)/2)
            for a in range(m+1):
                for b in range(m+1):
                    if a == 0 and b == 0: v = E
                    elif b == 0: v = -w[a-1]*E
                    elif a == 0: v = w[b-1]*E
                    else: v = ((1 if a == b else 0) - w[a-1]*w[b-1])*E
                    S[i*(m+1)+a, j*(m+1)+b] = v
    return S

worst_dual = mpf(0); worst_gap = None; runs = 0
for m, k, deg in [(1, 2, 3), (1, 4, 6), (1, 6, 9), (2, 3, 3), (2, 6, 4), (2, 8, 5)]:
    for size in [mpf(2), mpf(1)/2, mpf(1)/10]:
        for rep in range(3):
            X = [[size*(2*mpf(random.random())-1) for _ in range(m)] for _ in range(k)]
            L = lagrange(X, m, deg); logsum = mpf(0); G = []
            for i, x in enumerate(X):
                lam = shift(L[i], x, m); sq = mul(lam, lam); fam = []
                E = [tuple(1 if q == d else 0 for q in range(m)) for d in range(m)]
                Gj = [mul(sq, {E[d]: mpf(1)}) for d in range(m)]
                G0 = dict(sq)
                for d in range(m):
                    c = 2*lam.get(E[d], mpf(0))
                    for b, v in Gj[d].items(): G0[b] = G0.get(b, mpf(0)) - c*v
                fam = [G0]+Gj
                for a, g in enumerate(fam):
                    logsum += log(nrm2(g))
                    for j, y in enumerate(X):
                        J = jet(g, x, y, m)
                        for b in range(m+1):
                            target = 1 if (i == j and a == b) else 0
                            worst_dual = max(worst_dual, abs(J[b]-target))
            gap = log(det(cov(X, m))) + logsum   # must be >= 0
            worst_gap = gap if worst_gap is None else min(worst_gap, gap); runs += 1
print("clusters tested: %d; largest duality error %s; min of log det Cov + sum log ||hatG||^2 = %s (must be >= 0)" % (runs, mp.nstr(worst_dual, 3), mp.nstr(worst_gap, 5)))
