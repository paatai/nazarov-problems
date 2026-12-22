# Curated by Paata Ivanisvili
# Sanity checks (not used in the proofs) for the statements on maximizers.
# (P4) Proposition 4 for random measures; (T1) numerical maximizers over sums of at most N+1 atoms and the derivative formula;
# (P2),(C5) properties of the maximizers found.
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)

def minimizer(t, m, K):
    """coefficients of v_{mu,K} (degree N) for mu = sum m_j delta_{exp(i t_j)}, and cost^2"""
    ks = [0] + list(K); N = ks[-1]
    q = np.arange(N + 1)
    mom = np.exp(-1j * np.outer(q, t)) @ m
    d = np.zeros(N + 1, complex); d[0] = 1
    for k in range(1, N + 1):
        d[k] = -2 * sum(l * mom[l] * d[k - l] for l in range(1, k + 1)) / k
    C = np.zeros((len(ks), N + 1), complex)
    for r, k in enumerate(ks): C[r, :k + 1] = np.conj(d[k::-1])
    G = C @ C.conj().T                                   # G[r,s] = <C_r, C_s>
    e = np.zeros(len(ks)); e[0] = 1
    a = np.linalg.solve(G.T, e)                          # v = sum a_r C_r, <v, C_s> = 1_{s=0}
    v = a @ C
    return v, float(np.sum(abs(v) ** 2))

def ac(v, j): return np.sum(v[j:] * np.conj(v[:len(v) - j]))      # (|v|^2)^(j)

def prop4(t, m, v):
    N = len(v) - 1
    lhs = 2 * sum(j * (ac(v, j) * (np.exp(1j * j * t) @ m)).real for j in range(1, N + 1))
    return lhs, float(np.sum(np.arange(N + 1) * abs(v) ** 2))

w = 0
for _ in range(200):
    n = rng.integers(1, 6); K = sorted(rng.choice(np.arange(1, 9), size=rng.integers(1, 5), replace=False).tolist())
    t = rng.uniform(0, 2 * np.pi, n); m = rng.uniform(0.02, 0.8, n)
    v, c = minimizer(t, m, K); a, b = prop4(t, m, v); w = max(w, abs(a - b) / b)
print(f"(P4) 200 random cases: largest relative error {w:.1e}")

def best(M, K, seeds, restarts):
    n = max(K) + 1
    def unpack(x):
        t = np.concatenate([[0.0], x[:n - 1]]); y = x[n - 1:]; p = y * y; s = p.sum()
        return t, M * p / s
    f = lambda x: -np.log(minimizer(*unpack(x), K)[1])
    out = None
    starts = list(seeds) + [np.concatenate([rng.uniform(0, 2 * np.pi, n - 1), rng.uniform(0.2, 1, n)]) for _ in range(restarts)]
    for x0 in starts:
        r = minimize(f, x0, method="BFGS", options=dict(gtol=1e-9, maxiter=400))
        if out is None or r.fun < out.fun: out = r
    t, m = unpack(out.x)
    return t, m, out

grid = 2 * np.pi * np.arange(20000) / 20000
def report(K, M):
    h = 1e-3
    t, m, r = best(M, K, [], 12)
    lm = []
    for MM in (M - h, M + h):
        tt, mm, rr = best(MM, K, [r.x], 3); lm.append(2 * MM - rr.fun)
    v, c = minimizer(t, m, K); N = len(v) - 1
    val = abs(np.exp(1j * np.outer(grid, np.arange(N + 1))) @ v) ** 2
    V2 = val.max(); U = V2 / c
    keep = m > 1e-6 * M; tk, mk = t[keep], m[keep]
    # merge coinciding atoms
    z = np.exp(1j * tk); groups = []
    for zz, ww in zip(z, mk):
        for g in groups:
            if abs(g[0] - zz) < 1e-3:
                g[0] = (g[0] * g[1] + zz * ww) / (g[1] + ww); g[0] /= abs(g[0]); g[1] += ww; break
        else: groups.append([zz, ww])
    at = [abs(np.polyval(v[::-1], g[0])) ** 2 / V2 for g in groups]
    fq = float(np.sum(np.arange(N + 1) * abs(v) ** 2)) / c
    dlog = (lm[1] - lm[0]) / (2 * h)
    # integral in Corollary 5(i): symmetrized around each atom (a plain grid sum is unstable if an atom is very close to a node)
    sg = (np.arange(100000) + 0.5) * np.pi / 100000; e = np.arange(N + 1)
    F = lambda th: abs(np.exp(1j * np.outer(th, e)) @ v) ** 2
    ci = 0.0
    for z0, w0 in groups:
        a0 = np.angle(z0)
        ci += w0 * np.mean((F(np.array([a0]))[0] - 0.5 * (F(a0 + sg) + F(a0 - sg))) / (2 * np.sin(sg / 2) ** 2))
    print(f"K={K} M={M}: cost^2={c:.6f} (>= {1+4*M*M:.4f}) atoms={len(groups)} (N={N}) min|v|^2/V^2 on supp={min(at):.6f}  "
          f"d/dM log m={dlog:.5f} 2U={2*U:.5f}  | (i) {ci/c:.5f} f={fq:.5f} | U={U:.4f} <= 1+2f/M={1+2*fq/M:.3f}, max(2,sqrt(2pi f/M))={max(2,np.sqrt(2*np.pi*fq/M)):.3f}, "
          f"(6.2): {M*U/np.pi/np.tan(np.pi/2/U):.4f} <= f | log cost^2={np.log(c):.3f} <= {2*M+4*np.sqrt(2*np.pi*N*M):.2f}", flush=True)
for K in ([2], [2, 3], [1, 3], [3, 4], [2, 5]):
    for M in (0.5, 1.5, 3.0): report(K, M)

# K = {2,5}: two branches of critical measures cross; there V is not constant on the set of maximizers.
# Branch B: two antipodal atoms, cost^2 = 1+4M^2, U = (1+2M)^2/(1+4M^2). Branch A: followed from the maximizer at M = 0.5.
K = [2, 5]; t, m, r = best(0.5, K, [], 12); x = r.x; prev = None
for M in np.arange(0.50, 1.21, 0.05):
    n = max(K) + 1
    def unpack(x):
        t = np.concatenate([[0.0], x[:n - 1]]); y = x[n - 1:]; p = y * y
        return t, M * p / p.sum()
    r = minimize(lambda x: -np.log(minimizer(*unpack(x), K)[1]), x, method="BFGS", options=dict(gtol=1e-9)); x = r.x
    v, c = minimizer(*unpack(x), K); V2 = (abs(np.exp(1j * np.outer(grid, np.arange(6))) @ v) ** 2).max()
    print(f"branch A, M={M:.2f}: cost^2-(1+4M^2)={c-1-4*M*M:+.5f}  V_A={np.sqrt(V2):.4f}  V_B={1+2*M:.4f}")
