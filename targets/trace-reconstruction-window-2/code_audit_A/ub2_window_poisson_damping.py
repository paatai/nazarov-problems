# Curated by Paata Ivanisvili
# N203, hostile audit A. The remaining analytic steps of UB2 that Theorem M uses unchanged:
# (1) window tail (3.9) with c = 1/8;  (2) the logarithmic bound (3.10): int log(U/|P(e^{it})|) dmu <= log U - log|P(e^{-s1+iw})| for features of
# real pairs of words;  (3) Lemma 4.1 (damping of products), adversarial;  (4) (4.20) and the bound for (1+|v|)/|2+v|;
# (5) the count N_j <= 4N_{j-1}+1 against D_* = 4^h;  (6) (4.11): F(Z*) = z0^d S_f(s,w).
import itertools, math
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(11)

worst = 0
for _ in range(20000):
    s = 10**rng.uniform(-3, 0.6); sig = 10**rng.uniform(-0.5, 1.5) / s; de = 10**rng.uniform(-2, 0)
    l = np.arange(0, min(200000, int(60 / s) + 2)); mean = l / sig**2
    if len(l) > 20000: l = np.unique(np.geomspace(1, len(l), 4000).astype(int)) - 1; w = np.gradient(l.astype(float)); mean = l / sig**2
    else: w = np.ones(len(l))
    pr = norm.sf((de * s - mean) * sig) + norm.cdf((-de * s - mean) * sig)
    left = (np.exp(-s * l) * pr * w).sum()
    right = (1 + 1 / s) * (2 * math.exp(-de**2 * s**2 * sig**2 / 8) + math.exp(-de * s**2 * sig**2 / 2))
    worst = max(worst, left / right)
print("(1) window tail: largest left/right = %.4f (must be <= 1)" % worst)

def feature(word, k, z):
    n = len(word); f = np.zeros(n + 1, complex)
    for q in itertools.combinations(range(1, n + 1), k):
        if all(word[i - 1] for i in q): f[q[-1]] += np.prod([z[h]**(q[h + 1] - q[h]) for h in range(k - 1)])
    return f
gap = np.inf; idf = 0
for _ in range(300):
    n = int(rng.integers(3, 11)); k = int(rng.integers(1, 4)); x = rng.integers(0, 2, n); y = x.copy(); d = int(rng.integers(1, n + 1)); y[d - 1] ^= 1; y[d:] = rng.integers(0, 2, n - d)
    z = np.exp(-10**rng.uniform(-2, .5, k - 1) + 1j * rng.uniform(-3, 3, k - 1)); D = feature(y, k, z) - feature(x, k, z)
    assert np.abs(D[:d]).max() < 1e-12
    if np.abs(D).max() < 1e-9: continue
    sg = rng.uniform(1, 20); c = D[d:] * np.exp(-np.arange(n - d + 1)**2 / (2 * sg**2)); U = max(1, np.abs(c).sum())
    s1 = 10**rng.uniform(-2, .6); om = rng.uniform(-2.0023, 2.0023) * s1
    # Cauchy average of a 2 pi-periodic function = Poisson average on the circle; logarithmic singularities: fine midpoint rule
    t = (np.arange(2**18) + .5) / 2**18 * 2 * np.pi; r = math.exp(-s1); pk = (1 - r * r) / (1 + r * r - 2 * r * np.cos(t - om)) / 2**18
    P = np.polyval(c[::-1], np.exp(1j * t)); val = np.polyval(c[::-1], np.exp(-s1 + 1j * om))
    gap = min(gap, (math.log(U) - math.log(abs(val))) - (np.log(U / np.abs(P)) * pk).sum())
    # (6): F(Z*) = z0^d S_f
    s, w0 = 10**rng.uniform(-2, .5), rng.uniform(-2, 2); z0 = np.exp(-s + 1j * w0)
    F = sum((np.prod([y[i - 1] for i in q]) - np.prod([x[i - 1] for i in q]) + 0.0) * z0**q[0] * np.prod([(z[h] * z0)**(q[h + 1] - q[h]) for h in range(k - 1)]) for q in itertools.combinations(range(1, n + 1), k))
    idf = max(idf, abs(F - z0**d * (D * np.exp((-s + 1j * w0) * (np.arange(n + 1) - d))).sum()) / (1 + abs(F)))
print("(2) log U - log|P(z)| - Poisson average of log(U/|P|): smallest value %.2e (must be >= 0 up to the quadrature error)" % gap)
print("(6) F(Z*) = z0^d S_f(s,w): largest error %.1e" % idf)

mn = np.inf
for _ in range(300000):
    N = int(10**rng.uniform(0, 3)); m = int(rng.integers(1, N + 1)); ga = 10**rng.uniform(-6, 0)
    typ = rng.integers(3)
    if typ == 0: th, mult = 10**rng.uniform(-4, 1), m                       # m equal angles, the extremal case of Cauchy-Schwarz
    elif typ == 1: th, mult = 1 / N * 10**rng.uniform(-1, 1), m
    else: th, mult = rng.uniform(0, 1 / N), N
    T = mult * ga * min(th, N * th * th) * (1 + (rng.random() < .5) * rng.random()) + 1e-300; psi = mult * th
    one = -math.expm1(-2 * T); den = math.expm1(-T)**2 + 4 * math.exp(-T) * math.sin(psi / 2)**2
    if den > 0: mn = min(mn, one / den / ga)
print("(3) Lemma 4.1: smallest Re((1+z)/(1-z))/gamma = %.3f (own proof: c_3 = 0.096 is enough)" % mn)

xi = 10**rng.uniform(-6, 4, 10**6); ze = rng.choice([-1, 1], 10**6) * 10**rng.uniform(-6, 4, 10**6); im = rng.choice([-1, 1], 10**6) * 10**rng.uniform(-4, 4, 10**6)
def one_minus(w): return 4 * w.real / np.abs(w + 1)**2 / (1 + np.abs((w - 1) / (w + 1)))
v = -.5 + 1j * im; L = one_minus(xi / 2 + 1j * (ze + xi * im)); R = one_minus(xi + 1j * ze) / (4 * (1 + np.abs(v))**2)
print("(4) (4.20): smallest left/right = %.3f (must be >= 1)" % (L / R).min())
N = 0; good = True
for h in range(1, 60): N = 4 * N + 1; good &= (N + 1 <= 4**h) and N == (4**h - 1) // 3
print("(5) N_h + 1 = (4^h+2)/3 <= 4^h for h < 60:", good)
