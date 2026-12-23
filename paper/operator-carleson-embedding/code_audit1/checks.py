# Curated by Paata Ivanisvili
# Independent numerical checks for paper audit 1 (evidence only; no proof depends on them).
import numpy as np, itertools, sys
np.set_printoptions(precision=4, suppress=True)

print("1. Theorem 5(b): C(mu-bar) = sup_p |M_p|^2 and C(mu), by frequencies")
def norms(d):
    n = [4 * 16.0 ** (j - 1) for j in range(1, d + 1)]
    lr = [np.log1p(-16.0 ** (1 - l)) for l in range(2, d + 1)]          # log r_l
    H = np.array([[1.0 / (l - j) if j < l else 0.0 for j in range(1, d + 1)] for l in range(2, d + 1)])
    def norm2(e):                                                         # e[l][j] = exponent of r_l
        M = H * np.exp(np.clip(np.array(e), -700, 0)); return np.linalg.norm(M, 2) ** 2
    anti = 0
    ps = sorted({n[k] * s for k in range(d) for s in (1, 1.5, 2, 4, 8, 12, 15.9)})
    for p in ps:
        e = [[(p - n[j]) * lr[l] if n[j] <= p else -1e9 for j in range(d)] for l in range(d - 1)]
        anti = max(anti, norm2(e))
    ana = max(norm2([[n[j] * lr[l] for j in range(d)] for l in range(d - 1)]), 0)   # p = 0
    return anti, ana
for d in (2, 5, 10, 20, 40, 80, 160):
    a, b = norms(d)
    print("   d=%4d  C(mu-bar)=%.3f (<10)   C(mu)>=%.3f   C(mu)/log(d)^2=%.3f" % (d, a, b, b / np.log(d) ** 2))

print("2. Lemma 8.3 and (8.2): two depth-first orders")
def orders(n):
    a, b = {}, {}
    def dfs(v, o, left):
        for s in ('01' if left else '10'):
            w = v + s
            if len(w) <= n: o[w] = len(o) + 1; dfs(w, o, left)
    dfs('', a, True); dfs('', b, False)
    return a, b
for n in range(1, 8):
    a, b = orders(n); N0 = 2 ** (n + 1) - 2; assert len(a) == N0
    leaves = [v for v in a if len(v) == n]; worst = 0
    A = sorted(a.values())
    for al in range(0, N0 + 1):
        for be in range(0, N0 + 1):
            V = [u for u in leaves if a[u] >= al and b[u] >= be]
            if not V: continue
            det = [v for v in a if a[v] <= al and b[v] <= be]
            k = max([len(v) for v in det], default=0)
            assert sorted(len(v) for v in det) == list(range(1, k + 1))             # a path from the root
            assert all(u.startswith(v) for u in V for v in det)
            # conditional measure of E_u on I0 x J0 is at most 2^-(number of undetermined vertices on the path)
            s = sum(2.0 ** -sum(1 for i in range(1, n + 1) if u[:i] not in det) for u in V)
            worst = max(worst, s)
    q = 1.0
    for i in range(n): q = 1 - (1 - q / 2) ** 2
    print("   n=%d  max of nu_0(Q x Q)/(|I0||J0|) <= %.4f   |U|=%.4f <= 4/(n+4)=%.4f" % (n, worst, q, 4 / (n + 4)))

print("3. Exact enumeration for n=2 (all 2^12 digit patterns): total mass and |U|")
n = 2; a, b = orders(n); N0 = 6; leaves = [v for v in a if len(v) == n]; mass = U = 0
for bits in itertools.product((0, 1), repeat=2 * N0):
    x, y = bits[:N0], bits[N0:]
    o = {v: (x[a[v] - 1] + y[b[v] - 1]) % 2 == 0 for v in a}
    c = sum(all(o[u[:i]] for i in range(1, n + 1)) for u in leaves)
    mass += c; U += c > 0
print("   nu_0 =", mass / 4 ** N0, "  |U| =", U / 4 ** N0, "  q_2 =", 1 - (1 - 0.75 / 2) ** 2)

print("4. Remark 5.2: sup over |z|<=r, 1-|lambda|>=e^{-4d} of |k_lambda^o(z)|, compared with e^{d/2}")
for d in (4, 8, 16):
    r = -np.expm1(-d); s = np.exp(-np.linspace(0, 4 * d, 4001))                   # s = 1-|lambda|
    v = np.sqrt(s * (2 - s)) / (1 - (1 - s) * r)
    print("   d=%2d  sup=%.4g   e^{d/2}=%.4g   ratio=%.3f" % (d, v.max(), np.exp(d / 2), v.max() / np.exp(d / 2)))

print("5. (7.7): int |d_z G(z,w)| dv(z) / log(1/|w|)")
def integral(w, nr=2400, nt=2400):
    # polar coordinates about w would be exact at the singularity; here a shifted fine grid is enough
    t = (np.arange(nt) + 0.5) / nt * 2 * np.pi
    s = (np.arange(nr) + 0.5) / nr; rho = 1 - (1 - s) ** 2; dr = 2 * (1 - s) / nr   # finer near the circle
    tot = 0
    for r_, d_ in zip(rho, dr):
        z = r_ * np.exp(1j * t)
        tot += np.sum((1 - w * w) / (2 * abs(1 - w * z) * abs(z - w))) * 2 * np.log(1 / r_) * r_ * d_
    return tot * (2 * np.pi / nt) / np.pi
for w in (0.01, 0.1, 0.5, 0.9, 0.97):
    print("   |w|=%.2f  %.3f" % (w, integral(w) / np.log(1 / w)))

print("6. (7.8)-(7.9) for one point mass: int (dM x, g') dv = (J* 1_Q x, g), g = z^s")
def lhs(w, s, nr=1500, nt=1024):
    # M is the potential of the point mass itself (no smoothing): M = G(z,w)/l(w); the identity is the same
    t = (np.arange(nt) + 0.5) / nt * 2 * np.pi; tot = 0
    rs = (np.arange(nr) + 0.5) / nr
    for r_ in rs:
        z = r_ * np.exp(1j * t)
        dG = -(1 - w * w) / (2 * (1 - w * z) * (z - w)) / np.log(1 / w)
        tot += np.sum(dG * np.conj(s * z ** (s - 1))) * 2 * np.log(1 / r_) * r_ / nr
    return tot * (2 * np.pi / nt) / np.pi
for w, s in ((0.6, 1), (0.6, 3), (0.8, 2)):
    print("   w=%.1f s=%d  left=%.5f  right=conj(w^s)=%.5f" % (w, s, lhs(w, s).real, w ** s))

print("7. Fix M3: phi = sum_{j!=k} z^{n_j+n_k} E_jk/(j-k), nu = (phi')^* phi' dv; C(nu) <= 4 pi^2 = 39.48, C(nu-bar) >= c log^2 d")
def ry(d):
    ln = np.log(4) + np.arange(d) * np.log(16.0); J, K = np.meshgrid(range(d), range(d), indexing='ij')
    H = np.where(J != K, 1.0 / np.where(J != K, J - K, 1), 0.0); ana = 0
    for p in range(d):                                                       # frequencies s = n_p * factor
        for q in (1, 1.5, 2, 4, 8, 15.9):
            ls = ln[p] + np.log(q); e = np.logaddexp(ln[J], ln[K]) - np.logaddexp(ls, ln[J])
            ana = max(ana, np.linalg.norm(H * np.exp(np.clip(e, -700, 700)) * (ln[K] <= ls + 1e-12), 2) ** 2)
    G = np.zeros((d, d))                                                      # Gram matrix for f_k = x_k z^{n_k}
    for j in range(d):
        a = np.logaddexp(ln[j], ln); S = np.logaddexp(a[:, None], ln[None, :])
        G += np.exp(a[:, None] + a[None, :] - 2 * S) * np.outer(H[j], H[j])
    return ana, np.ones(d) @ G @ np.ones(d) / d
for d in (2, 5, 10, 20, 40, 80, 160):
    a, q = ry(d); print("   d=%4d  C(nu), sampled frequencies: %.3f   test function for nu-bar: %.3f   divided by log(d)^2: %.3f" % (d, a, q, q / np.log(d) ** 2))
