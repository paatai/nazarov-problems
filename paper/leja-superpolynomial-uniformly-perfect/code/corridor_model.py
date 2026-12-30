# Curated by Paata Ivanisvili
# Numerical model for Section 8 of the paper: M layers of p sites on arcs with a common gap, a central cluster and, if passive = 1, one further
# cluster next to every site.  Q = const * prod (z-c_I)^{N_I} (zeros at the centres instead of the circles of Lemma 4.1).  Leaves = solutions of
# Q(z) = chi_I(z) near c_I; every leaf is represented by its two end points.  The greedy process is carried out by the program leja_greedy.cpp.
# Compile: g++ -O3 -march=native -ffast-math -fopenmp-simd leja_greedy.cpp -o leja_greedy -lmvec -lm
# Usage:   python3 corridor_model.py p M X d eps Dmin theta start passive g
#          d = descent per layer, eps = radius of a cluster / radius of its layer, Dmin = smallest number of leaves in a cluster,
#          start = index of the starting point, g = additional height of the clusters that are not main clusters
import numpy as np, sys, subprocess
a = sys.argv; p, M, X, dl, eps, Dmin, theta, start, pas, gm = int(a[1]), int(a[2]), float(a[3]), float(a[4]), float(a[5]), float(a[6]), float(a[7]), int(a[8]), int(a[9]), float(a[10])
al = 2 / np.sqrt(p); b = np.cos(al / 2); th = np.pi * (np.arange(p) + .5) / p; t = 2 * np.arccos(b * np.cos(th)); Lam = np.exp(1j * t)
r = X ** (np.arange(M) - M + 0.0); sites = (r[:, None] * Lam[None, :]).ravel(); lay = np.repeat(np.arange(M), p)
sub = [np.array([(m >> i) & 1 for i in range(p)], bool) for m in range(2**p - 1)]
om = np.concatenate([Lam, np.exp(1j * np.linspace(0, 2 * np.pi, 200))]); mu = {}
for m, S in enumerate(sub): mu[m] = np.log(np.abs(Lam[~S][:, None] - Lam[S][None, :])).sum(1).max() if S.any() else 0.
gain = min(mu[m] + np.log(np.abs(X * om[:, None] - Lam[~S][None, :])).sum(1).min() for m, S in enumerate(sub))
def logf(l, z): return np.log(np.abs(1 - z / (r[l] * Lam)))
def passive_level(z, lz):
    F = np.array([logf(l, z) for l in range(M)]); full = np.concatenate([[0], np.cumsum(F.sum(1))]); best = -np.inf
    for l in range(M):
        for m, S in enumerate(sub): best = max(best, -dl * l - mu[m] + full[l] + F[l][S].sum() + 0.3 * dl * abs(l - lz))
    return gm + best
c = [0.]; layer = [-1]; main = [False]; s0 = [0.1 * r[0]]; beta = [passive_level(0., -1)]
for q, l in zip(sites, lay):
    c.append(q); layer.append(l); main.append(True); s0.append(eps * r[l]); beta.append(-dl * l + sum(logf(k, q).sum() for k in range(l)))
    if pas: q2 = q + 0.03 * r[l]; c.append(q2); layer.append(l); main.append(False); s0.append(eps * r[l]); beta.append(passive_level(q2, l))
c = np.array(c, complex); layer = np.array(layer); main = np.array(main); s0 = np.array(s0); beta = np.array(beta); Q = len(c)
D = np.abs(c[:, None] - c[None, :]); np.fill_diagonal(D, s0); w = np.linalg.solve(-np.log(D), np.ones(Q)); F0 = 1 / w.sum(); w = w * F0
N0 = Dmin / w.min(); DI = np.round(N0 * w).astype(int); N = DI.sum(); logC = N0 * F0; leaf = []; clus = []; hval = []
for I in range(Q):
    oth = np.arange(Q) != I; inner = np.array([q for l in range(max(layer[I], 0)) for q in r[l] * Lam]); n = DI[I]; K0 = logC + beta[I] + (DI[oth] * np.log(np.abs(c[I] - c[oth]))).sum()
    lh = lambda z: -beta[I] - (np.log((1 - z[:, None] / inner[None, :]) / (1 - c[I] / inner)[None, :]).sum(1) if len(inner) else 0)
    ze = -K0 / n + 2j * np.pi * np.arange(n) / n
    for it in range(80):
        z = c[I] + np.exp(ze); G = n * ze + K0 - beta[I] - lh(z) + (DI[oth] * np.log((z[:, None] - c[oth][None, :]) / (c[I] - c[oth])[None, :])).sum(1) - 2j * np.pi * np.arange(n)
        d = (DI[oth] / (z[:, None] - c[oth][None, :])).sum(1) + ((1 / (z[:, None] - inner[None, :])).sum(1) if len(inner) else 0); st = G / (n + d * np.exp(ze)); ze = ze - st
        if np.abs(st).max() < 1e-13: break
    leaf.append(c[I] + np.exp(ze)); clus.append(np.full(n, I)); hval.append(np.real(lh(leaf[-1])) * np.ones(n))
x = np.concatenate(leaf); cl = np.concatenate(clus); hv = np.concatenate(hval); si = np.array([np.abs(leaf[I] - c[I]).mean() for I in range(Q)]); de = si[cl] / DI[cl]
dev = []                                                         # check of the balance: -log|w'(x_i)| = -log|h_I(x_i)| + log(delta_I) + const
for i in np.random.default_rng(0).choice(N, min(N, 400), replace=False): dev.append(-np.log(np.abs(np.delete(x, i) - x[i])).sum() + hv[i] - np.log(de[i]))
dev = np.array(dev); print(f"p={p} M={M} X={X} passive={pas}: gain {gain:.3f}, descent {dl}; clusters {Q}, N={N}, D by layer {[int(DI[layer==l].mean()) for l in range(-1,M)]}; balance of the N first nodes: spread {np.ptp(dev):.3f}")
e = (x - c[cl]) / np.abs(x - c[cl]); cand = np.concatenate([x - theta * de * e, x + theta * de * e]); open("c.bin", "wb").write(cand.real.astype(float).tobytes() + cand.imag.astype(float).tobytes())
subprocess.run(["nice", "-n", "10", "./leja_greedy", str(2 * N), str(N + p * M + 5), str(start), "c.bin", "out.txt"], check=True)
o = np.loadtxt("out.txt"); idx = o[:, 0].astype(int); lf = idx % N; cnt = np.zeros(N, int); nv = np.zeros(Q, int); sec = []
for tt, l in enumerate(lf):
    if cnt[l]: sec.append((tt, cl[l], cnt[l], [int(DI[layer == k].sum() - nv[layer == k].sum()) for k in range(-1, M)]))
    else: nv[cl[l]] += 1
    cnt[l] += 1
f = sec[: p * M]; ok = all(main[s[1]] and layer[s[1]] == k // p and s[2] == 1 for k, s in enumerate(f)) and len({s[1] for s in f}) == p * M
n = f[-1][0]; nodes = cand[idx[:n]]; lw = np.log(np.abs(cand[idx[n]] - nodes)).sum(); k0 = [k for k in range(n) if cl[lf[k]] == 0]
dep = [lw - np.log(np.abs(np.delete(nodes, k) - nodes[k])).sum() for k in k0]
print("  unvisited leaves by layer at the first second visit in each layer:", [f[k * p][3] for k in range(M)])
print(f"  the first {p*M} second visits are in the main clusters, layer after layer: {ok}; n={n}; log(||w_n||/|w_n'(x_k)|)+log(D_0/s_0) for the centre: {min(dep)+np.log(DI[0]/si[0]):.2f}...{max(dep)+np.log(DI[0]/si[0]):.2f}", flush=True)
