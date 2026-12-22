# Curated by Paata Ivanisvili
# Evidence only: the construction for Theorem 2.7 / Theorem 1 (a) in dimension one, K=(0,1), D=(0,u).
#  (1) the composition inequality  tau N(x)+(1-tau) N(y) >= N(x) N(y)/N(v),  tau = y(x-v)/(v(x-y)),  for random log-concave densities
#  (2) sum_i pi_i N(q_i) >= N(1)^(1-delta) N(u')^delta  and  sum_i pi_i q_i = (1-delta+delta r)^m
#  (3) for the actual set A: min over many log-concave nu of nu(A)-nu(D)^delta, nu log-affine on segments, or with random concave exponents
import numpy as np
rng = np.random.default_rng(1)
G = 200001; t = np.linspace(0, 1, G); h = t[1] - t[0]

def random_logconcave():
    kind = rng.integers(4); s = lambda: rng.choice([-1, 1]) * 10 ** rng.uniform(-1, 3.3)
    if kind == 0: V = s() * t
    elif kind == 1: V = -np.maximum(s() * (t - rng.random()), s() * (t - rng.random()))
    elif kind == 2: V = -10 ** rng.uniform(0, 5) * (t - rng.uniform(-.2, 1.2)) ** 2
    else: V = -sum(np.maximum(0, abs(s()) * (t - rng.random())) + np.maximum(0, abs(s()) * (rng.random() - t)) for _ in range(3)) + s() * t
    a, b = np.sort(rng.random(2)) if rng.random() < .6 else (0, 1)
    if rng.random() < .5: a = 0
    V = np.where((t >= a) & (t <= b), V, -np.inf); V = V - V.max(); f = np.exp(V)
    return f

def cdf(f): return np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * h)])

def weights(u1, d, m):
    r = u1 ** (1 / m); v = r ** np.arange(m + 1); q = (1 - d) * v[:-1] + d * v[1:]            # q[0]=q_1 > ... > q[m-1]=q_m
    pi = [1.0]
    for j in range(1, m):
        tau = [q[j] * (q[i] - v[j]) / (v[j] * (q[i] - q[j])) for i in range(j)]
        pi = [pi[i] * tau[i] for i in range(j)] + [sum(pi[i] * (1 - tau[i]) for i in range(j))]
    return q, np.array(pi), r

def buildA(u, u1, d, m, ell):
    q, pi, r = weights(u1, d, m); iv = [(0.0, q[-1])]; al = np.cumsum(pi)
    for i in range(m - 2, -1, -1):                       # interval (q_{i+2}, q_{i+1}) in 1-based notation, density alpha = pi_1+...+pi_{i+1}
        a, b = q[i + 1], q[i]; k = int(np.ceil((b - a) / ell)); L = (b - a) / k
        iv += [(a + j * L, a + (j + al[i]) * L) for j in range(k)]
    return np.array(iv), q, pi, r

worst1 = 9
for _ in range(4000):
    N = cdf(random_logconcave()); 
    if N[-1] < 1e-6 * h: continue
    N /= N[-1]; iy, ivv, ix = np.sort(rng.integers(100, G, 3))
    if ix == iy or N[ivv] < 1e-9: continue
    y, v, x = t[iy], t[ivv], t[ix]; tau = y * (x - v) / (v * (x - y))
    worst1 = min(worst1, (tau * N[ix] + (1 - tau) * N[iy] - N[ix] * N[iy] / N[ivv]))
print("(1) composition inequality, smallest difference over random log-concave densities: %.2e" % worst1)
for d in (.2, .5, .8):
    for u in (.05, .3, .7):
        u1 = u + min(.05, (1 - u) / 3); m = 12; iv, q, pi, r = buildA(u, u1, d, m, 2e-3)
        w2 = w3 = 9
        for _ in range(1500):
            f = random_logconcave(); N = cdf(f)
            if N[-1] < 1e-9: continue
            N /= N[-1]; I = lambda z: np.interp(z, t, N)
            w2 = min(w2, pi @ I(q) - I(u1) ** d); w3 = min(w3, (I(iv[:, 1]) - I(iv[:, 0])).sum() - I(u) ** d)
        for s in np.concatenate([-np.geomspace(1e-3, 3000, 60), np.geomspace(1e-3, 3000, 60)]):     # exact formulas for log-affine nu on (0,z) and (a,1)
            for z in np.concatenate([np.linspace(u, 1, 41), q, iv[::7, 0]]):
                c = max(0, s * z); E = lambda x: (np.exp(s * np.minimum(x, z) - c) - np.exp(-c)) / s; T = E(z)
                if T > 0: w3 = min(w3, ((E(iv[:, 1]) - E(iv[:, 0])).sum() / T - (E(u) / T) ** d))
        print(f"(2),(3) delta={d} u={u}: |A|={np.diff(iv).sum():.5f} = (1-d+d r)^m = {(1-d+d*r)**m:.5f}, u^delta={u**d:.5f}, (SD) {1-d+d*u:.4f};  min of (2): {w2:.2e},  min nu(A)-nu(D)^delta: {w3:.2e}")
