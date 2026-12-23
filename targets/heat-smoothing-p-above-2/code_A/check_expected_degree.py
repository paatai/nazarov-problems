# Curated by Paata Ivanisvili
# Floating point checks (evidence only) for Theorems E and F and for the open inequality (ED) of constructor_A.md.
#   D_s(R) = sum_{j=0}^{n-1} dist^2( R , R^s P_j )  in L^2 of the uniform measure on {-1,1}^n ,  R >= 0 , 0 <= s <= 1.
#  (1) Theorem E: E H N H + D_{2/p}(|H|) - d E H^2 >= 0 for random tails f of level d, H = sgn(f)|f|^{p/2}
#  (2) two points: D_s(R) <= (1-s)^2 E R N R ; products: D_s(R) = sum of the one-coordinate terms
#  (3) leaves: D_s(R 1_w) for a subcube w equals 2^{-|w|} D_s of the restriction
#  (4) open inequality (ED): largest value of D_s(R)/E R N R found by a local search over all R > 0, n <= 6
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(11)

def basis(n):
    X = np.array(list(itertools.product([1, -1], repeat=n))).reshape(2 ** n, n)
    S = sorted(range(2 ** n), key=lambda i: (bin(i).count("1"), i)); lev = np.array([bin(i).count("1") for i in S])
    M = np.ones((2 ** n, 2 ** n))
    for c, s in enumerate(S):
        for i in range(n):
            if s >> i & 1: M[:, c] *= X[:, i]
    return X, M, lev

def energy(u, M, lev):
    c = M.T @ u / len(u)
    return np.sum(lev * c * c)

def D(R, s, M, lev):
    """sum over j of dist^2(R, R^s P_j); R may vanish on some points (they are dropped)"""
    ok = R > 0; N = len(R); n = lev.max(); tot = 0.0
    w = R[ok] ** s
    for j in range(n):
        B = w[:, None] * M[np.ix_(ok, lev <= j)]
        q, r, = np.linalg.qr(B) if B.shape[0] >= B.shape[1] and ok.all() else (None, None)
        if q is None:
            u, sv, _ = np.linalg.svd(B, full_matrices=False); q = u[:, sv > 1e-10 * sv[0]]
        res = R[ok] - q @ (q.T @ R[ok]); tot += np.sum(res ** 2) / N
    return tot

print("Curated by Paata Ivanisvili")
out = {}
for p in (2.5, 4.0, 7.0, 20.0):
    m = np.inf
    for t in range(120):
        n = int(rng.integers(2, 8)); d = int(rng.integers(1, n + 1)); X, M, lev = basis(n)
        g = rng.standard_normal(2 ** n) * np.exp(rng.uniform(0, 1.5) * rng.standard_normal(2 ** n))
        c = M.T @ g / 2 ** n; c[lev < d] = 0; f = M @ c; f /= np.mean(np.abs(f) ** p) ** (1 / p)
        H = np.sign(f) * np.abs(f) ** (p / 2); R = np.abs(H)
        if R.min() < 1e-7: continue
        m = min(m, energy(H, M, lev) + D(R, 2 / p, M, lev) - d)
    print(f"(1) p={p}: min of E HNH + D_(2/p)(|H|) - d = {m:.6f}")

m2 = 0; m3 = 0
for t in range(4000):
    a, b = np.exp(rng.normal(size=2) * 3); s = rng.random()
    dd = 0.5 * (a * b) ** (2 * s) * (a ** (1 - s) - b ** (1 - s)) ** 2 / (a ** (2 * s) + b ** (2 * s))
    m2 = max(m2, dd / (0.25 * (a - b) ** 2) / (1 - s) ** 2)
for t in range(60):
    n = int(rng.integers(2, 7)); X, M, lev = basis(n); s = rng.random(); a = np.tanh(rng.normal(size=n))
    fac = 1 + a * X; R = np.prod(fac, axis=1); tot = 0
    for i in range(n):
        x, y = 1 + a[i], 1 - a[i]
        dd = 0.5 * (x * y) ** (2 * s) * (x ** (1 - s) - y ** (1 - s)) ** 2 / (x ** (2 * s) + y ** (2 * s))
        tot += dd * np.prod([1 + a[l] ** 2 for l in range(n) if l != i])
    m3 = max(m3, abs(D(R, s, M, lev) - tot) / max(tot, 1e-12))
print(f"(2) largest two-point ratio / (1-s)^2 = {m2:.6f};  largest relative error in the additivity for products = {m3:.2e}")

m4 = 0
for t in range(30):
    n = 5; X, M, lev = basis(n); s = rng.uniform(.1, .9); R = np.exp(rng.normal(size=2 ** n)); k = int(rng.integers(1, 4))
    ind = (X[:, :k] == 1).all(axis=1); _, M2, lev2 = basis(n - k)
    m4 = max(m4, abs(D(R * ind, s, M, lev) - D(R[ind], s, M2, lev2) / 2 ** k))
print(f"(3) largest error in the localization to a subcube = {m4:.2e}")

def search(n, s, starts):
    X, M, lev = basis(n); N = 2 ** n; best = 0
    def fun(x):
        x = x - x.max(); v = np.exp(x); w = np.exp(s * x)
        Q, _ = np.linalg.qr(w[:, None] * M); a = Q.T @ v; acc = np.zeros(N); DD = 0; g = np.zeros(N)
        for j in range(n):
            i = lev == j; acc = acc + Q[:, i] @ a[i]; e = v - acc; DD += e @ e; g += 2 * v * e - 2 * s * acc * e
        c = M.T @ v / N; NH = M @ (lev * c); E = v @ NH
        return -np.log(DD / E), -(g / DD - 2 * v * NH / E)
    for t in range(starts):
        x0 = rng.normal(size=N) * rng.uniform(.1, 2)
        if t % 2: x0 = np.log(np.cosh(X @ (rng.uniform(.1, 1) * np.ones(n)))) + .05 * rng.normal(size=N)
        r = minimize(fun, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=500), bounds=[(-30, 30)] * N)
        best = max(best, np.exp(-r.fun))
    return best

for s in (0.25, 0.5, 0.75):
    print(f"(4) s={s}: largest D_s(R)/E RNR found for n=1..6: " + " ".join(f"{search(n, s, 8):.4f}" for n in range(1, 7)) + f"   ((1-s)^2 = {(1-s)**2:.4f})")
