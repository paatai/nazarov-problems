# Curated by Paata Ivanisvili
# D3 for random zonotopes (exact finite sums), and the derivative identity behind D4,
# d|Pi K_t| = 2 int h_{Pi^2 K} replaced by c h_K, tested in the form
# d/dt |Pi K_t| = (32/3)*6*d/dt int |[v1xv2,v3xv4,v5xv6]| dN_t(v1) dN^5  (no solution needed).
import numpy as np, itertools
rng = np.random.default_rng(3)
det = lambda a, b, c: np.dot(a, np.cross(b, c))

def vol(V):                       # zonoid with h = sum |x.v_i| (weights are absorbed in v_i)
    n = len(V); return 8 * sum(abs(det(V[i], V[j], V[k])) for i, j, k in itertools.combinations(range(n), 3))
def pi_gen(V):                    # generators of Pi K
    n = len(V); return np.array([4 * np.cross(V[i], V[j]) for i, j in itertools.combinations(range(n), 2)])
def W(V):
    n = len(V); D = np.array([[[det(a, b, c) for c in V] for b in V] for a in V]); tot = 0.0
    I = np.indices((n,) * 4).reshape(4, -1)
    for e in range(n):
        for f in range(n):
            a, b, c, d = I
            q = np.stack([D[b, c, d] * D[a, e, f], -D[a, c, d] * D[b, e, f], D[a, b, d] * D[c, e, f], -D[a, b, c] * D[d, e, f]])
            two = ((q > 0).sum(0) == 2) & ((q < 0).sum(0) == 2)
            tot += (np.abs(q).min(0) * two).sum()
    return tot
for n in (4, 5, 6):
    V = rng.standard_normal((n, 3)); k = vol(V); p = vol(pi_gen(V))
    print("n=%d  8|K|^2-|PiK| = %.10g   (64/9)W = %.10g" % (n, 8 * k * k - p, 64 / 9 * W(V)))
V = rng.standard_normal((6, 3)); X = rng.standard_normal((6, 3)); h = 1e-6
def hpi2(x, V): return np.abs(pi_gen(pi_gen(V)) @ x).sum()
dP = (vol(pi_gen(V + h * X)) - vol(pi_gen(V - h * X))) / (2 * h)
G = lambda U: sum(hpi2(np.cross(U[i], V[j]), V) for i in range(6) for j in range(6) if i != j) / 8
dG = (G(V + h * X) - G(V - h * X)) / (2 * h)
print("d|PiK_t|/dt = %.8g   (32/3)*6*d/dt int h_{Pi^2K}(v1xv2)/8 dN_t dN = %.8g" % (dP, 64 * dG))
