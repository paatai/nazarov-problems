# Numerical tests for the blind reconstruction (evidence only, not used in any proof).
# A. Extremal problem behind T1: S^2 = sup |h^(N)|^2 over h with the allowed spectrum and rho^-2 int_F |h|^2 + int_{T\F} |h|^2 <= 2.
#    With the Gram matrix G of the allowed monomials in L^2(dx/W), S^2 = 2 (G^-1)_{NN}.  T1 claims (weaker) S <= bound.
#    The analytic part is truncated to degrees N..N+P, so the computed value is a lower bound of S that increases with P.
# B. The inequality dist(1, span{C_j}) >= prod sigma(k_i-k_{i-1}-1)/sigma(k_i) >= K^-r for polynomials u with u(0) = 1.
import numpy as np
from mpmath import mp, matrix, mpf, lu_solve, pi as mpi, sin as msin, cos as mcos
rng = np.random.default_rng(134)

def smallest_r(ks, L):
    n = len(ks); kk = [L]+list(ks)
    kap = lambda j: 0 if j < 0 else (L if j == 0 else ks[j-1])
    for r in range(1, n+2):
        if all(kk[i]-kk[i-1] > kap(i-r) for i in range(1, n+1)): return r

def arcs(nu, m):
    """m disjoint arcs of total length nu, as (centre, length)"""
    l = rng.dirichlet(np.ones(m))*nu; g = rng.dirichlet(np.ones(m))*(1-nu); x = 0.0; out = []
    for a, b in zip(l, g): out.append((x+a/2, a)); x += a+b
    return out

def extremal(nu, rho, ks, L, P, m, digits=60):
    mp.dps = digits
    A = arcs(nu, m); c = mpf(rho)**-2-1
    def t(q):                                  # Fourier coefficient int (1/W) e(-q x) dx
        if q == 0: return 1+c*sum(mpf(l) for _, l in A)
        re = sum(msin(mpi*q*mpf(l))/(mpi*q)*mcos(2*mpi*q*mpf(x)) for x, l in A)
        im = -sum(msin(mpi*q*mpf(l))/(mpi*q)*msin(2*mpi*q*mpf(x)) for x, l in A)
        return c*(re+1j*im)
    fr = [-k for k in reversed(ks)]+list(range(-L, 0))+list(range(0, P+1)); n = len(fr); z = fr.index(0)
    cache = {}
    def tt(q):
        if q not in cache: cache[q] = t(q)
        return cache[q]
    G = matrix(n, n)
    for i in range(n):
        for j in range(n): G[i, j] = tt(fr[i]-fr[j])
    e = matrix(n, 1); e[z] = 1
    return float((2*lu_solve(G, e)[z].real)**0.5)

print("A. nu, rho, number of arcs, L, heads, r | extremal value | bound of T1 | log(value)/log(rho) and exponent of T1")
worst = 0
tests = [((1,), 0), ((1, 3), 0), ((1, 3, 7), 0), ((2, 5, 11, 23), 0), ((1, 2, 4, 8, 16), 0), ((1, 2, 3, 5, 7, 11, 17), 0), ((1, 2, 3, 4), 0), ((3, 4, 9, 20), 0),
         ((3,), 1), ((5, 11), 2), ((4, 9, 19), 1), ((3, 5, 9, 17), 2)]
for ks, L in tests:
    r = smallest_r(ks, L)
    for nu in (0.9, 0.97):
        for rho in (0.1, 0.001):
            for m in (1, 3):
                v = extremal(nu, rho, ks, L, 14, m)
                ex = nu-(r if L == 0 else r+2)*(1-nu); b = 2**0.5*2**L*rho**ex; worst = max(worst, v/b)
                if m == 1: print(f"   {nu} {rho} {m} L={L} {ks} r={r} | {v:.3e} | {b:.3e} | {np.log(v)/np.log(rho):.3f} {ex:.3f}")
print("   largest quotient value/bound over all tests (must be <= 1):", round(worst, 4))

print("B. random polynomials u, u(0) = 1: number of tests, smallest value of dist*K^r and of dist/product (both must be >= 1)")
def gram_dist(u, ks):
    n = max(ks)+1; C = np.zeros((len(ks), n), complex)
    for a, k in enumerate(ks):
        for q in range(k+1):
            if k-q < len(u): C[a, q] = u[k-q]
    Q, _ = np.linalg.qr(C.T); e = np.zeros(n, complex); e[0] = 1
    return np.linalg.norm(e-Q@(Q.conj().T@e))
low1 = low2 = 1e9; cnt = 0
for _ in range(20000):
    n = rng.integers(1, 7); ks = np.unique(np.cumsum(rng.integers(1, 9, n))) if rng.random() < .5 else np.unique(np.floor(rng.uniform(1.2, 2.6)**np.arange(1, n+1)).astype(int))
    ks = [int(k) for k in ks if k > 0]; r = smallest_r(ks, 0)
    u = (rng.standard_normal(ks[-1]+1)+1j*rng.standard_normal(ks[-1]+1))*rng.choice([0.05, .5, 5]); u[rng.random(len(u)) < rng.random()] = 0; u[0] = 1
    K = np.abs(np.fft.fft(u, 4096)).max(); d = gram_dist(u, ks)
    s = np.sqrt(np.cumsum(np.abs(u)**2)); kk = [0]+ks
    pr = np.prod([s[kk[i]-kk[i-1]-1]/s[kk[i]] for i in range(1, len(kk))])
    low1 = min(low1, d*K**r); low2 = min(low2, d/pr); cnt += 1
print("  ", cnt, round(low1, 4), round(low2, 6))
