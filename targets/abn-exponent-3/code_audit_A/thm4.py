# Curated by Paata Ivanisvili
"""N131, hostile audit of constructor_A.md (third round): Theorem 4 and Lemma 3, tested from the definitions.

part 1: K_S = sup |f^(0)|^2 / int |f^|^2 rho over f in L^2(S), rho = 1 - sum a_i 1_{I_i} with nested intervals I_i that contain 0
        (so rho is monotone on both sides of 0).  K_S = <1_S, Q^{-1} 1_S>, Q = 1 - sum a_i * (kernel of the band I_i on L^2(S)).
        Random unions S are compared with one interval J, |J| = |S| = 1.
part 2: the tail inequality (6.1) and the orthonormality of (E_k(x) M'(x)^{-1/2})_{M(x)=y} for random unions S.
Gauss-Legendre rule on every component; one thread."""
import numpy as np
from numpy.polynomial.legendre import leggauss
pi = np.pi; rng = np.random.default_rng(11)

def nodes(iv, n):
    x, w = leggauss(n)
    return np.concatenate([(a+b)/2+(b-a)/2*x for a, b in iv]), np.concatenate([(b-a)/2*w for a, b in iv])

def kernel(I, x):
    d = x[:, None]-x[None, :]; l = I[1]-I[0]
    return np.exp(-2j*pi*(I[0]+I[1])/2*d)*l*np.sinc(l*d)

def K(S, Is, a, extra=0):
    n = 30+int(3*max(d-c for c, d in S)*max(1, np.abs(Is).max()))+extra
    x, w = nodes(S, n); q = np.sqrt(w)
    Q = np.eye(len(x), dtype=complex)-sum(ai*q[:, None]*kernel(I, x)*q for ai, I in zip(a, Is))
    return (q @ np.linalg.solve(Q, q.astype(complex))).real

def random_union(n, gap):
    l = rng.dirichlet(np.ones(n)); g = rng.exponential(gap, n)+1e-3; S = []; p = -1.
    for a, b in zip(l, g): S.append((p, p+a)); p += a+b
    return S

def part1(N):
    worst = -9; quad = 0
    for k in range(N):
        S = random_union(rng.integers(2, 5), rng.choice([.03, .3, 1.5])); m = rng.integers(1, 4)
        L, R = np.sort(rng.uniform(0, 3, m)), np.sort(rng.uniform(0, 3, m)); Is = [(-u, v) for u, v in zip(L, R)]
        a = rng.dirichlet(np.ones(m+1))[:m] if m > 1 else np.array([1.])
        r = K(S, Is, a)/K([(-.5, .5)], Is, a); worst = max(worst, r)
        if k % 25 == 0: quad = max(quad, abs(K(S, Is, a, 12)/K([(-.5, .5)], Is, a, 12)/r-1))
    print("Theorem 4: %d random unions (2-4 components), 1-3 nested intervals: largest K_S/K_J = %.6f; change with more nodes %.1e" % (N, worst, quad))

def part2(N, X=60.):
    """f = trigonometric polynomial times a double-zero bump on every component, so f^ and g_k^ decay fast.
    Tails are integrals over [t,X] and [-X,-t]; the mass outside [-X,X] is measured with Plancherel (left over)."""
    e1 = 0; e2 = [-9, -9]; at0 = [0, 0]; left = 0; k = 0
    while k < N:
        n = rng.integers(2, 5); S = random_union(n, .5)
        if min(d-c for c, d in S) < .12: continue
        k += 1; A = np.poly([s[0] for s in S]); B = np.poly([s[1] for s in S]); be = .5
        D = np.trim_zeros(np.where(np.abs(A-B) < 1e-13, 0, A-B), 'f'); pk = np.sort(np.roots(D).real); ck = -2*be*np.polyval(A, pk)/np.polyval(np.polyder(D), pk)
        assert (ck > 0).all() and all(S[j][1] < pk[j] < S[j+1][0] for j in range(n-1))
        M = lambda x: be*(np.polyval(A, x)+np.polyval(B, x))/np.polyval(D, x)
        E = lambda x: np.array([np.ones_like(x)]+[np.sqrt(c)/(x-p) for c, p in zip(ck, pk)]); dM = lambda x: 1+sum(c/(x-p)**2 for c, p in zip(ck, pk))
        def solve(y):
            r = []
            for lo, hi in S:
                for _ in range(60):
                    mid = (lo+hi)/2
                    if M(mid) > y: hi = mid
                    else: lo = mid
                r.append((lo+hi)/2)
            return np.array(r)
        co = rng.normal(size=9)+1j*rng.normal(size=9); am = rng.normal(size=n)+1j*rng.normal(size=n)
        def f(x):
            v = sum(c*np.exp(2j*pi*.7*(j-4)*x) for j, c in enumerate(co)); w = np.zeros(len(x), complex)
            for (c, d), a in zip(S, am): w += np.where((x > c) & (x < d), a*((x-c)*(d-x)*4/(d-c)**2)**2, 0)
            return v*w
        y, wy = nodes([(-be, be)], 220); g = np.zeros((n, len(y)), complex)
        for i, v in enumerate(y):
            r = solve(v); V = E(r)/np.sqrt(dM(r)); e1 = max(e1, abs(V @ V.T-np.eye(n)).max()); g[:, i] = (E(r)*f(r)/dM(r)).sum(1)
        x, wx = nodes(S, 120); z = np.linspace(-X, X, 24001); h = z[1]-z[0]
        F = np.abs(np.exp(-2j*pi*np.outer(z, x)) @ (wx*f(x)))**2; G = sum(np.abs(np.exp(-2j*pi*np.outer(z, y)) @ (wy*g[j]))**2 for j in range(n))
        nf = (wx*abs(f(x))**2).sum(); ng = (wy*abs(g)**2).sum(); e1 = max(e1, abs(ng/nf-1)); left = max(left, abs(1-F.sum()*h/nf), abs(1-G.sum()*h/ng))
        o = len(z)//2
        for q, st in enumerate((2, 1)):   # steps 2h and h; trapezoidal rule (at t = 0 both sides of (6.1) are equal, so the end point weight matters)
            d = (G-F)[o % st::st]*h*st/nf; c = len(d)//2
            for v in (d[c:], d[:c+1][::-1]): tail = np.cumsum(v[::-1])[::-1]-v/2; e2[q] = max(e2[q], tail.max()); at0[q] = max(at0[q], abs(tail[0]))
    print("Lemma 3: %d random unions: orthonormality and norms, largest error %.1e" % (N, e1))
    print("(6.1), both sides, all t >= 0 on a grid of step 2h and h, h = %.4f: largest (tail of the g_k) - (tail of f), relative to |f|^2: %.1e, %.1e; at t = 0 (equality in theory): %.1e, %.1e; mass outside [-%g,%g]: at most %.1e" % (h, *e2, *at0, X, X, left))

if __name__ == "__main__":
    part1(1500); part2(60)
