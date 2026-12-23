# Curated by Paata Ivanisvili
# Hostile audit of N108 (n = 3), evidence only. For random zonotopes Z = sum b_j [-w_j, w_j] in R^3 (not solutions of the equation) and the random triangle of Section 5:
# (1) law of a side = normalised cone-volume measure of Z, {2 h_Z(e_i) |F_i| / (3|Z|)};  (2) law of a vertex = {2 b_j h_{Pi Z}(w_j) / (3|Z|)};
# (3) H(side) - H(vertex) = I(XY ; YZ | X), an exact identity, which gives Theorem 3 with its case of equality.
# So for a solution, with L = Pi K, the two laws are the normalised cone-volume measures of K and of L.
# (4) The constant in S_{Z(rho/2)} = Phi_#(|v x w| rho x rho): total mass and support function, for smooth densities rho (quadrature).
import numpy as np, itertools, math
rng = np.random.default_rng(1080); unit = lambda v: v / np.linalg.norm(v)
H = lambda q: -sum(x * math.log(x) for x in q if x > 0)
err = np.zeros(3); gap = []; pen = []
for trial in range(400):
    n = int(rng.integers(4, 10)); near = trial % 8 == 0
    if near: th = rng.uniform(0, math.pi, n - 1); W = np.r_[np.c_[np.cos(th), np.sin(th), 0 * th], [unit(rng.normal(size=3))]]
    else:
        W = []
        for v in rng.integers(-2, 3, (60, 3)):
            if np.any(v) and all(np.linalg.norm(np.cross(v, u)) > 1e-9 for u in W): W.append(v.astype(float))
            if len(W) == n: break
        W = np.array([unit(v) for v in W]); n = len(W)
        if np.linalg.matrix_rank(W) < 3: continue
    b = np.exp(rng.normal(size=n) * rng.uniform(0, 3)); P = {}
    for t in itertools.permutations(range(n), 3):
        d = abs(np.linalg.det(W[list(t)]))
        if d > 1e-10: P[t] = b[t[0]] * b[t[1]] * b[t[2]] * d
    s = sum(P.values()); P = {k: v / s for k, v in P.items()}; V = 8 * s / 6; line = {}; F = []
    for i, j in itertools.combinations(range(n), 2):
        if (i, j) in line: continue
        e = unit(np.cross(W[i], W[j])); on = [k for k in range(n) if abs(W[k] @ e) < 1e-10]
        for c in itertools.combinations(on, 2): line[c] = len(F)
        F.append((e, sum(4 * b[p] * b[q] * np.linalg.norm(np.cross(W[p], W[q])) for p, q in itertools.combinations(on, 2))))
    l = lambda i, j: line[min(i, j), max(i, j)]
    side, ver, xa, xaa, xap = {}, {}, {}, {}, {}
    for (x, y, z), q in P.items():
        a, ap = l(x, y), l(y, z)
        for D, k in ((side, ap), (ver, x), (xa, (x, a)), (xaa, (x, a, ap)), (xap, (x, ap))): D[k] = D.get(k, 0) + q
    hZ = lambda u: float((b * abs(W @ u)).sum()); hP = lambda u: float(sum(f[1] * abs(f[0] @ u) for f in F))         # Pi Z = sum |F_i| [-e_i, e_i]
    err[0] = max(err[0], max(abs(side[i] - 2 * hZ(f[0]) * f[1] / (3 * V)) for i, f in enumerate(F))); err[1] = max(err[1], max(abs(ver[j] - 2 * b[j] * hP(W[j]) / (3 * V)) for j in range(n)))
    Hs, Hv = H(side.values()), H(ver.values()); I = H(xa.values()) + H(xap.values()) - H(ver.values()) - H(xaa.values()); err[2] = max(err[2], abs(Hs - Hv - I))
    (pen if any(sum(abs(w @ f[0]) < 1e-10 for w in W) == n - 1 for f in F) else gap).append(Hs - Hv)                       # near-pencil: some line contains all points but one
print('largest errors of (1), (2), (3): %.1e %.1e %.1e' % tuple(err)); print('H(side) - H(vertex): near-pencils, max |.| = %.1e (%d); other configurations, min = %.6f (%d)' % (max(map(abs, pen)), len(pen), min(gap), len(gap)))
# (4)
m = 60; z, wz = np.polynomial.legendre.leggauss(m); ph = (np.arange(2 * m) + .5) * math.pi / m; S = np.array([(math.sqrt(1 - c * c) * math.cos(f), math.sqrt(1 - c * c) * math.sin(f), c) for c in z for f in ph]); w = np.repeat(wz, 2 * m) * math.pi / m
rho = 1 + .8 * S[:, 2]**2 + .5 * S[:, 0] * S[:, 1]                    # an even density; K = Z(rho/2)
from numpy.linalg import norm
u = unit(np.array([.3, -.5, .8])); keep = rng.permutation(len(S)); tot = 0; sup = 0
for k in range(0, len(S), 400):
    C = np.cross(S[k:k + 400, None, :], S[None, :, :]); q = (rho * w)[k:k + 400, None] * (rho * w)[None, :]; tot += (norm(C, axis=2) * q).sum(); sup += (np.abs(C @ u) * q).sum()   # total mass of the image; int |x.u| of the image
# direct: K smooth, h_K = 1/2 int |x.v| rho; h_{Pi K}(u) = area of K|u-perp = (1/2) int |u.n| dS_K. Shadow of a zonoid: boundary curve from its generating measure projected to u-perp
a = unit(np.cross(u, [1, 0, 0])); c = np.cross(u, a); G = np.c_[S @ a, S @ c]; t = np.linspace(0, 2 * math.pi, 4001)[:-1]; hs = np.array([.5 * (np.abs(G @ np.array([math.cos(x), math.sin(x)])) * rho * w).sum() for x in t]); dt = t[1] - t[0]; hp = (np.roll(hs, -1) - np.roll(hs, 1)) / (2 * dt)
print('(4) h_{Pi K}(u): from the formula %.5f, area of the shadow %.5f' % (sup / 2, .5 * ((hs**2 - hp**2) * dt).sum()))
