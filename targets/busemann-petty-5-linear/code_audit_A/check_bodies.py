# Curated by Paata Ivanisvili
# Independent numerical tests on convex bodies (evidence only; no proof depends on them).
import math
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(7)

print("1. Proposition 2 by finite differences: linear images of l_p balls, also translated (0 in the interior, not symmetric)")
worst = 1e9; cnt = 0
for n in (2, 3, 4, 6, 9):
    for _ in range(60):
        p = rng.uniform(1.15, 9); ps = p/(p-1)
        A = rng.normal(size=(n, n))+0.7*np.eye(n); Ai = np.linalg.inv(A)
        sym = rng.random() < 0.5
        x = rng.normal(size=n); x /= np.sum(abs(x)**p)**(1/p)
        a = np.zeros(n) if sym else 0.6*rng.random()*(A@x)
        h = lambda v: np.sum(abs(A.T@v)**ps)**(1/ps)+a@v
        def rho(v):                                   # |A^{-1}(r v - a)|_p = 1
            f = lambda r: np.sum(abs(Ai@(r*v-a))**p)**(1/p)-1
            hi = 1.0
            while f(hi) < 0: hi *= 2
            return brentq(f, 0, hi, xtol=1e-14, rtol=1e-14)
        for _ in range(4):
            v = rng.normal(size=n); v /= np.linalg.norm(v)
            Q, _ = np.linalg.qr(np.column_stack([v, rng.normal(size=(n, n-1))])); E = Q[:, 1:]
            t = 2e-5
            def grad(F): return np.array([(F(math.cos(t)*v+math.sin(t)*E[:, i])-F(math.cos(t)*v-math.sin(t)*E[:, i]))/(2*math.sin(t)) for i in range(n-1)])
            H, r = h(v), rho(v); d = grad(h)@grad(rho)-r*(H-r)
            worst = min(worst, d/(H*H)); cnt += 1
print("   %d points, smallest value of (<grad h,grad rho> - rho(h-rho))/h^2: %.2e" % (cnt, worst))

# ---- samplers: uniform in the cube and in the l_1 ball, both with covariance I
def cube(N, m): return rng.uniform(-math.sqrt(3), math.sqrt(3), size=(N, m))
def cross(N, m):
    g = rng.exponential(size=(N, m))*rng.choice([-1, 1], size=(N, m))
    r = np.sum(abs(g), axis=1)+rng.exponential(size=N)
    return g/r[:, None]*math.sqrt((m+1)*(m+2)/2)

print("2. Lemma 3.1: product of a cube and an l_1 ball (isotropic), T = diag(t,..,t,s,..,s), det T = 1, maximum of E|TZ|^{-1}")
for n in (10, 20, 40, 80, 160):
    m = n//2; N = 200000
    a, b = np.sum(cube(N, m)**2, 1), np.sum(cross(N, n-m)**2, 1)
    phi = lambda u: np.mean((math.exp(2*u)*a+math.exp(-2*u)*b)**-.5)
    us = np.linspace(-.6, .6, 241); v = [phi(u) for u in us]; u = us[int(np.argmax(v))]
    w = (math.exp(2*u)*a+math.exp(-2*u)*b)
    c1, c2 = np.mean(w**-1.5*math.exp(2*u)*a)/m, np.mean(w**-1.5*math.exp(-2*u)*b)/(n-m)
    print("   n=%3d: t/s=%.3f, sqrt(n)|Sigma-s^2 I|/s^2 = %.2f, sqrt(n) phi(T)=%.4f >= sqrt(n) phi(I)=%.4f, balance of E|X|^-3 X_i^2: %.3f" %
          (n, math.exp(2*u), math.sqrt(n)*abs(math.exp(4*u)-1)/2, math.sqrt(n)*phi(u), math.sqrt(n)*phi(0), c1/c2))

print("3. Lemma 4.1: B = traceless part of n^{-1/2} sum e_i^4 (norm normalized), X uniform in the cube and in the l_1 ball")
def quartic(x):                                       # harmonic part of sum x_i^4
    n = x.shape[1]; s2 = np.sum(x**2, 1); s4 = np.sum(x**4, 1)
    return s4-6/(n+4)*s2*s2+3*n/((n+2)*(n+4))*s2**2
def normB(n):                                         # Hilbert-Schmidt norm of the symmetric tensor of this form
    # ||B||^2 = <B, sum e_i^4> because B is the orthogonal projection of sum e_i^4
    return math.sqrt(n*(1-6/(n+4)+3*n/((n+2)*(n+4))))
for n in (10, 20, 40, 80, 160):
    out = []
    for S in (cube, cross):
        f = quartic(S(100000, n))/normB(n)
        out += [abs(f.mean())/math.sqrt(n), math.sqrt(np.mean(f**2)/n), np.mean(f**8)**.125/math.sqrt(n)]
    print("   n=%3d: |EF|/sqrt n, ||F||_2/sqrt n, ||F||_8/sqrt n:  cube %.3f %.3f %.3f   l_1 ball %.3f %.3f %.3f" % (n, *out))
print("   random traceless B, n=6,8,10 (full tensors), cube: ||F||_2 (no factor sqrt n expected)")
for n in (6, 8, 10):
    T = rng.normal(size=(n,)*4); import itertools
    B = sum(np.transpose(T, q) for q in itertools.permutations(range(4)))/24
    I = np.eye(n)
    def sym2(M):                                      # symmetrization of I (x) M
        X = np.einsum('ij,kl->ijkl', I, M); return sum(np.transpose(X, q) for q in itertools.permutations(range(4)))/24
    # remove traces: B - sym(I x M), M symmetric, solved linearly
    idx = [(i, j) for i in range(n) for j in range(i, n)]
    cols = []
    for (i, j) in idx:
        M = np.zeros((n, n)); M[i, j] = M[j, i] = 1; cols.append(np.einsum('iikl->kl', sym2(M)).ravel())
    c = np.linalg.lstsq(np.array(cols).T, np.einsum('iikl->kl', B).ravel(), rcond=None)[0]
    M = np.zeros((n, n))
    for q, (i, j) in zip(c, idx): M[i, j] += q; M[j, i] += q if i != j else 0
    B = B-sym2(M); tr = abs(np.einsum('iikl->kl', B)).max(); B /= np.linalg.norm(B)
    x = cube(40000, n); F = np.einsum('ijkl,ai,aj,ak,al->a', B, x, x, x, x, optimize=True)
    print("   n=%2d: largest trace %.0e, |EF|=%.3f, ||F||_2=%.3f" % (n, tr, abs(F.mean()), math.sqrt(np.mean(F**2))))

print("4. Lemma 5.1 for bodies in the position (not solutions): eps^2 = E_{p x p} Theta, K = cube, l_1 ball, both cut by a ball of radius 1.15 sqrt n")
from scipy.special import gammaln
for n in (12, 20, 40, 80):
    cn = math.exp(gammaln((n-1)/2)*2-gammaln(n/2)-gammaln((n-2)/2))   # 1/E(1-t^2)^{-1/2}
    def Theta(t):
        z = 1-t*t
        return cn*((n-3)**2*z**-.5-(n-4)*(4*n-18)*z**-1.5+3*(n-4)*(n-6)*z**-2.5)
    res = []
    for S in (cube, cross):
        x = S(60000, n); r = np.linalg.norm(x, axis=1); x = x[r < 1.15*math.sqrt(n)]; r = np.linalg.norm(x, axis=1)
        v = x/r[:, None]; w = 1/r; tot = 0.; den = 0.
        M = len(v)//2; v1, v2, w1, w2 = v[:M], v[M:2*M], w[:M], w[M:2*M]
        vals = []
        for sh in range(0, 400):
            k = (sh*61) % M; t = np.sum(v1*np.roll(v2, k, 0), 1); W = w1*np.roll(w2, k)
            vals.append(np.sum(W*Theta(t))/np.sum(W))
        res.append((np.mean(vals)*n, np.std(vals)/math.sqrt(len(vals))*n))
    print("   n=%2d: n*eps^2 = %.2f +- %.2f (cube), %.2f +- %.2f (l_1 ball)" % (n, *res[0], *res[1]))
