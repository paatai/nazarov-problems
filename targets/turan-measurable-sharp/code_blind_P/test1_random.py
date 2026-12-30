# Curated by Paata Ivanisvili
# Test 1: Theorem P (h=1 after scaling).  For fixed p and I (length L) the inequality for ALL E is
#   m(c) := |{t in I : |p(t)| <= c sup_I|p|}| <= 4 L c^{1/N}   for all c in (0,1],
# because every E is contained in the sublevel set {|p| <= sup_E|p|}.
# R(p,I) := sup_c m(c)/(L c^{1/N}) must be <= 4.  Also a direct test with random unions of intervals.
import numpy as np, sys
rng = np.random.default_rng(20261229)
def logabs(t, phi, r):
    # log |e^{it} - r e^{i phi}|, summed over the zeros
    s = np.sin((t[:, None] - phi[None, :]) / 2.0)
    return 0.5 * np.log((1 - r) ** 2 + 4 * r * s * s + 1e-300).sum(axis=1)
def R_of(phi, r, L, N, n=20000):
    t = (np.arange(n) + 0.5) * (L / n)
    v = logabs(t, phi, r); v = v - v.max()
    v.sort()
    j = np.arange(1, n + 1)
    k0 = 20                       # ignore the first grid points (discretisation)
    return np.exp(np.max(np.log(j[k0:] / n) - v[k0:] / N))
def zeros(kind, N, L):
    if kind == 0: return rng.uniform(0, 2*np.pi, N), np.ones(N)
    if kind == 1: return rng.uniform(0, 2*np.pi, N), np.exp(rng.normal(0, .3, N))
    if kind == 2: return rng.uniform(0, L, N), np.ones(N)
    if kind == 3:                 # Chebyshev zeros in a random short interval at an end point of I
        w = L * 10 ** rng.uniform(-3, 0); x = w * (1 - np.cos(np.pi*(np.arange(N)+.5)/N)) / 2
        return x, np.ones(N)
    if kind == 4:                 # two clusters at the two ends of I
        w = L * 10 ** rng.uniform(-3, 0); x = w * rng.uniform(0, 1, N); q = rng.random(N) < .5
        return np.where(q, x, L - x), np.ones(N)
    if kind == 5:                 # cluster around the middle
        w = L * 10 ** rng.uniform(-3, 0); return L/2 + w * (rng.uniform(0, 1, N) - .5), np.ones(N)
    if kind == 6:                 # zeros opposite to I / outside
        return rng.uniform(L, L + 2*np.pi, N), np.exp(rng.normal(0, .05, N))
Ls = [0.01, .5, 1, 2, 2*np.pi/3, 2.5, 3, 4, 5, 6.2, 2*np.pi, 6.4, 7, 9, 12.6, 13, 20, 50]
print("max of R over 7 zero families x 150 random samples; bound = 4")
print("L       " + " ".join(f"N={N:<5d}" for N in (1,2,3,5,8,13)))
worst = 0
for L in Ls:
    row = []
    for N in (1,2,3,5,8,13):
        best = 0
        for kind in range(7):
            for _ in range(150):
                phi, r = zeros(kind, N, L)
                best = max(best, R_of(phi, r, L, N, 4000))
        row.append(best); worst = max(worst, best)
    print(f"{L:7.4f} " + " ".join(f"{x:7.4f}" for x in row), flush=True)
print("worst R:", worst)
# direct test with random unions of intervals
bad = 0; cnt = 0; mx = -9
for _ in range(20000):
    N = rng.integers(1, 9); L = 10 ** rng.uniform(-2, 1.8); phi, r = zeros(rng.integers(0, 7), N, L)
    m = rng.integers(1, 7); ends = np.sort(rng.uniform(0, L, 2*m)); 
    if rng.random() < .5: ends = np.sort(L * rng.uniform(0, 1, 2*m) ** rng.integers(1, 6))
    E = ends.reshape(-1, 2); meas = (E[:, 1] - E[:, 0]).sum()
    t = (np.arange(3000) + .5) * L / 3000; vI = logabs(t, phi, r).max()
    u = np.concatenate([np.linspace(a, b, 200) for a, b in E]); vE = logabs(u, phi, r).max()
    q = vI - vE - N * np.log(4 * L / meas); cnt += 1; mx = max(mx, q); bad += q > 1e-9
print("random unions of intervals: tests", cnt, "violations", bad, "max of log(LHS/RHS)", mx)
