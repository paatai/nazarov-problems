# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the lemmas and of Theorem 1 in constructor_A.md.
# delta = delta_mu for random atomic measures mu; C_k = sum_m conj(delta_{k-m}) z^m; cost^2 = det G(K)/det G({0} u K).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def delta_coeffs(atoms, masses, n):
    # delta_mu = exp(-2 sum_q mu^(q) z^q), mu^(q) = sum_j m_j conj(zeta_j)^q
    q = np.arange(1, n + 1)
    mu = (masses[None, :] * np.conj(atoms)[None, :] ** q[:, None]).sum(1)
    a = np.zeros(n + 1, complex); a[1:] = -2 * mu          # log delta coefficients
    d = np.zeros(n + 1, complex); d[0] = 1                  # exp of a power series: d' = a' d
    for k in range(1, n + 1):
        d[k] = sum(j * a[j] * d[k - j] for j in range(1, k + 1)) / k
    return d

def C(d, k):
    v = np.zeros(len(d), complex); v[:k + 1] = np.conj(d[k::-1]); return v

def gramdet(d, S):
    V = np.array([C(d, k) for k in S]); G = V.conj() @ V.T
    s, ld = np.linalg.slogdet(G); return ld

worst = {}
for trial in range(400):
    na = rng.integers(1, 4); M = rng.uniform(0.2, 2.0)
    atoms = np.exp(2j * np.pi * rng.uniform(size=na)); masses = rng.dirichlet(np.ones(na)) * M
    w = int(rng.integers(0, 3)); q = int(rng.integers(1, 4)); r = 1
    K, x = [], int(rng.integers(1, 3))
    for j in range(q):
        T = sorted(set([0] + list(rng.integers(0, w + 1, size=w))))
        Kj = [x + t for t in T]; K += Kj
        x = x + max(Kj) + 1 + int(rng.integers(0, 3))     # x_j - max K_{j-1} - 1 >= x_{j-1}
    n = max(K) + 2; d = delta_coeffs(atoms, masses, n)
    logcost2 = gramdet(d, K) - gramdet(d, [0] + K)
    bound = 2 * min(q, r) * (w + 1) * np.log(np.linalg.norm(d))   # ||delta_{<=n}||^(2 r(w+1)) <= ||delta||^...
    tailfree = 2 * min(q, r) * (w + 1) * M                           # e^{2 r (w+1) M}
    key = (w, q); worst[key] = max(worst.get(key, -1e9), logcost2 - tailfree)
    # shift-monotonicity and nesting on random patterns
    T = sorted(set([0] + list(rng.integers(0, w + 1, size=2)))); W = list(range(w + 1))
    vals = [gramdet(d, [y + t for t in T]) for y in range(0, n - w - 1)]
    valsW = [gramdet(d, [y + t for t in W]) for y in range(0, n - w - 1)]
    assert all(np.diff(vals) > -1e-9), "monotonicity fails"
    assert all(np.diff(vals) <= np.diff(valsW) + 1e-9), "nesting fails"
    assert logcost2 <= tailfree + 1e-9, ("theorem fails", K, logcost2, tailfree)
print("Curated by Paata Ivanisvili")
print("max of log cost^2 - 2 r (w+1) M over trials, by (w, q):")
for k in sorted(worst): print(k, round(worst[k], 3))
print("all assertions passed")
