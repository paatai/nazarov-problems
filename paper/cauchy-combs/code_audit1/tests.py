# Curated by Paata Ivanisvili
# Short tests for the paper cauchy-combs: (a) cyclic words without equal neighbours and without the pattern abab have at most 2K-2 letters;
# (b) (C5) and the ultrametric inequality for random sums of point masses (lines from infinity, J from the saddle points);
# (c) c_j = -m_j beta/alpha^2 for an isolated atom; (d) Example (4): residue a/b, positive densities, one level.
import numpy as np, itertools, random
random.seed(1); rng = np.random.default_rng(1)
def ok(w):
    n = len(w)
    if any(w[i] == w[(i + 1) % n] for i in range(n)): return False
    return not any(w[i] == w[k] and w[j] == w[l] and w[i] != w[j] for i, j, k, l in itertools.combinations(range(n), 4))
for K in (2, 3, 4):
    m = 0
    for n in range(2, 2 * K + 1):
        if any(len(set(w)) == K and ok(w) for w in itertools.product(range(K), repeat=n) if w[0] == 0): m = n
    print("(a) K=%d: longest word %d, 2K-2=%d" % (K, m, 2 * K - 2))
bad = tot = 0
for trial in range(12):
    N = random.randint(4, 7); x = rng.normal(size=N) + 1j * rng.normal(size=N); p = rng.random(N) + .2; m = p.sum()
    F = lambda z: (p / (z[..., None] - x)).sum(-1); U = lambda z: (p * np.log(abs(z[..., None] - x))).sum(-1)
    def down(z):                                               # steepest descent dz/du = 1/F, downwards; returns the index of the end
        z = np.array(z, complex)
        for _ in range(4000):
            d = abs(z[:, None] - x).min(1); act = d > 1e-3
            if not act.any(): break
            f = F(z[act]); k1 = np.conj(f) / abs(f); zz = z[act] - .5 * .05 * d[act] * k1; f = F(zz); z[act] -= .05 * d[act] * np.conj(f) / abs(f)
        return abs(z[:, None] - x).argmin(1)
    v = np.sort(rng.random(60)) * 2 * np.pi; c = (p * x).sum() / m; e = down(c + 60 * np.exp(1j * v))
    zc = np.roots(sum(p[k] * np.poly(np.delete(x, k)) for k in range(N))); ends = []
    for z in zc:
        f2 = -(p / (z - x) ** 2).sum(); dirs = np.exp(1j * (np.pi - np.angle(f2)) / 2); ends.append(down([z + 1e-3 * dirs, z - 1e-3 * dirs]))
    J = np.full((N, N), np.inf); np.fill_diagonal(J, -np.inf); comp = list(range(N))
    for i in np.argsort(U(zc)):
        a, b = comp[ends[i][0]], comp[ends[i][1]]
        for s in range(N):
            for t in range(N):
                if {comp[s], comp[t]} == {a, b} and a != b: J[s, t] = U(zc[i:i + 1])[0]
        comp = [a if q == b else q for q in comp]
    for i1, i2, i3, i4 in itertools.combinations(range(60), 4):
        v1, w1, v2, w2 = e[i1], e[i2], e[i3], e[i4]; tot += 1; bad += J[v1, w1] > max(J[v1, v2], J[w1, w2]) + 1e-9
print("(b) quadruples:", tot, "violations of (C5):", bad)
x = np.array([0, 1.3 + .4j, -.7 + 1.1j, .2 - 1.5j]); p = np.array([1., .7, .4, .9]); ck = (p[1:] / (0 - x[1:])).sum()
G = lambda z: np.exp((p[1:] * (np.log(z[..., None] - x[1:]) - np.log(-x[1:] + 0j))).sum(-1) / p[0]) * z          # q = G(z), up to a factor
h = 1e-3; t = h * np.exp(2j * np.pi * np.arange(16) / 16); g1 = (G(t) / t).mean(); g2 = (G(t) / t ** 2).mean(); alpha = 1 / g1; beta = -g2 / g1 ** 3
print("(c) c_j =", np.round(ck, 6), " -m beta/alpha^2 =", np.round(-p[0] * beta / alpha ** 2, 6))
a, b = .6, 1.7; s = np.linspace(a, b, 200001)[1:-1]; dens = np.sqrt((s ** 2 - a ** 2) / (b ** 2 - s ** 2)) / s / np.pi
print("(d) total mass a/b + 2*int density =", round(a / b + 2 * np.sum(dens) * (s[1] - s[0]), 3))
