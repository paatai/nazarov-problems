# Audit A, test 1: (F4), (F5a,b,c), monotonicity of psi, Lemma 6.
# Evidence only. Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 a1_elementary.py
import numpy as np
rng = np.random.default_rng(1)

def phi(x, p):
    x = np.asarray(x, float)
    return np.sign(x) * np.abs(x) ** (p - 1)

print("== F4: range of (phi(b+z)-phi(b))/(z(|b|+|z|)^(p-2)) on |b|+|z|=1 ==")
for p in (1.05, 1.3, 1.7, 2.0, 2.2, 2.5, 3.0, 5.0, 8.0):
    # z in (0,1] by symmetry (b,z)->(-b,-z); b = +-(1-z)
    z = np.concatenate([np.logspace(-6, 0, 200001), np.linspace(1e-4, 1, 200001)])
    lo, hi = np.inf, -np.inf
    for s in (1, -1):
        b = s * (1 - z)
        q = (phi(b + z, p) - phi(b, p)) / z
        lo, hi = min(lo, q.min()), max(hi, q.max())
    print(f"  p={p:4}: c_phi={lo:.4f}  C_phi={hi:.4f}")

print("== F5 (a),(b),(c): minimal slack (relative), 2e6 random multi-scale samples incl. zeros ==")
N = 2_000_000
def ms(n):
    x = np.exp(rng.uniform(np.log(1e-8), np.log(1e4), n)) * rng.choice([-1, 1], n)
    x[rng.random(n) < 0.03] = 0.0
    return x
for p in (2.0, 2.2, 2.5, 3.0, 5.0, 8.0):
    x, s, y = ms(N), np.abs(ms(N)), ms(N)
    # near-degenerate: s close to 2x (interval centred at 0)
    k = N // 4
    s[:k] = np.abs(2 * x[:k] * (1 + 1e-3 * rng.standard_normal(k)))
    y[:k] = -x[:k] * (1 + 1e-3 * rng.standard_normal(k))
    lhs = phi(x, p) - phi(x - s, p); rhs = 2 ** (2 - p) * s ** (p - 1)
    sc = np.abs(phi(x, p)) + np.abs(phi(x - s, p)) + 1e-300
    a = np.min((lhs - rhs) / sc)
    e = (lambda t: np.where(t == 0, 1.0 if p == 2 else 0.0, np.abs(t) ** (p - 2)))
    l2 = (phi(x, p) - phi(y, p)) * (x - y); r2 = 0.5 * (e(x) + e(y)) * (x - y) ** 2
    b = np.min((l2 - r2) / (np.abs(l2) + np.abs(r2) + 1e-300))
    print(f"  p={p:4}: (a) min slack {a:.2e}   (b) min slack {b:.2e}")
for p in (1.05, 1.3, 1.5, 1.7, 2.0):
    x, y = ms(N), ms(N)
    k = N // 4; y[:k] = -x[:k] * (1 + 1e-3 * rng.standard_normal(k))
    l = np.abs(phi(x, p) - phi(y, p)); r = 2 ** (2 - p) * np.abs(x - y) ** (p - 1)
    print(f"  p={p:4}: (c) max ratio lhs/rhs = {np.max(l[r>0]/r[r>0]):.6f}  (must be <= 1)")

print("== psi(b,t)=t(b+t)^(p-2) nondecreasing in t ==")
for p in (1.05, 1.3, 1.7, 2.5, 5.0):
    b = np.exp(rng.uniform(np.log(1e-6), np.log(1e6), 200000)); t = np.exp(rng.uniform(np.log(1e-6), np.log(1e6), 200000))
    t2 = t * (1 + rng.random(200000))
    f = lambda t: t * (b + t) ** (p - 2)
    print(f"  p={p}: min f(t2)/f(t) = {np.min(f(t2)/f(t)):.6f}")

print("== Lemma 6: worst ratio of sum_{u~v} nu_u K(u,v)/M_u to nu_v (must be <= 2), range of nu ==")
worst = 0
for trial in range(4000):
    n = int(rng.integers(1, 30))
    A = np.triu(rng.random((n, n)) < rng.choice([0.1, 0.3, 0.7, 1.0]), 1); A = A | A.T
    spread = rng.choice([1, 10, 40, 120])
    L = rng.uniform(-spread, spread, (n, n)); L = np.triu(L, 1); L = L + L.T
    if rng.random() < 0.5:  # hierarchical: K(u,v) depends on min/max of labels
        a = np.sort(rng.uniform(-spread, spread, n)); L = np.maximum.outer(a, a) if rng.random() < .5 else np.minimum.outer(a, a)
    K = np.where(A, np.exp(L), 0.0)
    kb = np.where(rng.random(n) < 0.3, np.exp(rng.uniform(-spread, spread, n)), 0.0)   # boundary part
    M = K.sum(1) + kb
    M = np.where(M > 0, M, np.exp(rng.uniform(-spread, spread, n)))  # isolated in I: only boundary neighbours
    o = np.argsort(M, kind="stable"); lognu = np.zeros(n)
    for i in range(n - 1):
        lognu[o[i + 1]] = lognu[o[i]] + min(np.log(M[o[i + 1]] / M[o[i]]), np.log(n))
    # sum_u nu_u K(u,v)/M_u / nu_v
    R = np.exp(lognu[:, None] - lognu[None, :]) * K / M[:, None]
    worst = max(worst, R.sum(0).max())
    assert lognu.min() >= -1e-12 and lognu.max() <= (n - 1) * np.log(max(n, 1)) + 1e-9
print(f"  worst ratio over 4000 random kernels: {worst:.4f}")
