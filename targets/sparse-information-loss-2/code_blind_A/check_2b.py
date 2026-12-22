# Curated by Paata Ivanisvili
# Section 8 (Statement 2(b)), n = 1, q = 2: Galerkin norms of the Hilbert transform and of A_S on L^2(u).
# Kernel 1/(x-y) (no factor 1/pi). Cells carry constant values of v, u = 1/v.
import numpy as np, sys

def build(nu, mode, ratio=1.6):
    q = 2.0
    X = nu ** (q / 2)
    delta = 2.0 ** (-6 - X)
    a_exp = (1 - 1 / X) / (q - 1)
    gens = [[(0.0, 1.0)]]
    for k in range(nu):
        g = []
        for (a, l) in gens[-1]:
            g += [(a + l / 4, l / 16), (a + 11 * l / 16, l / 16)]
        gens.append(g)
    cells = []          # (left, right, v, generation of the gap or nu)
    m = 8
    for (a, l) in gens[nu]:
        e = np.linspace(a, a + l, m + 1)
        cells += [(e[i], e[i + 1], 8.0 ** nu, nu) for i in range(m)]
    zs = {}
    gam = np.array(cells)
    def field(t, C):
        return np.sum(C[:, 2] * np.log(np.abs((t - C[:, 0]) / (t - C[:, 1]))))
    zrange = []
    for k in range(nu - 1, -1, -1):
        C = np.array(cells)
        new = []
        for (a, l) in gens[k]:
            lo, hi = a + 5.02 * l / 16, a + 10.98 * l / 16
            src = C if mode in ("good", "shift") else gam
            if mode == "mid":
                z = a + 8.0 * l / 16
            else:
                for _ in range(60):
                    mid = (lo + hi) / 2
                    if field(mid, src) > 0: lo = mid
                    else: hi = mid
                z = (lo + hi) / 2
                if mode == "shift": z += 0.05 * l
            zrange.append(16 * (z - a) / l)
            zs[(k, a)] = z
            # mesh of the three components of the gap, graded at z and at the end points
            d = [0.0]; h = delta
            while h < 1.0:
                d.append(h); h *= ratio
            pts = {a, a + l / 4, a + 5 * l / 16, a + 11 * l / 16, a + 3 * l / 4, a + l}
            for s in d:
                for t in (z - s * l, z + s * l):
                    if a + 5 * l / 16 < t < a + 11 * l / 16: pts.add(t)
            for (c0, c1) in ((a, a + l / 4), (a + 3 * l / 4, a + l), (a + 5 * l / 16, a + 11 * l / 16)):
                for s in (0.004, 0.008, 0.016, 0.03, 0.06, 0.12, 0.25, 0.5):
                    pts.add(c0 + s * (c1 - c0) ); pts.add(c1 - s * (c1 - c0))
            pts = sorted(pts)
            for p0, p1 in zip(pts[:-1], pts[1:]):
                c = (p0 + p1) / 2
                if a + l / 4 < c < a + 5 * l / 16 or a + 11 * l / 16 < c < a + 3 * l / 4: continue
                if p1 - p0 < 1e-15: continue
                rho = max(delta, abs(c - z) / l)
                new.append((p0, p1, 8.0 ** k / nu * rho ** a_exp, k))
        cells += new
    out = []
    d = 0.004
    while d < 200:
        out.append(d); d *= 1.7
    ed = [0.0] + out
    for p0, p1 in zip(ed[:-1], ed[1:]):
        cells.append((1 + p0, 1 + p1, 1.0 / nu, -1)); cells.append((-p1, -p0, 1.0 / nu, -1))
    C = np.array(sorted(cells))
    return C, gens, zrange

def hilbert_matrix(C):
    a1, a2 = C[:, 0], C[:, 1]
    L = a2 - a1; c = (a1 + a2) / 2
    F = lambda t: np.where(t == 0, 0.0, t * np.log(np.abs(t) + (t == 0)))
    D = c[:, None] - c[None, :]
    G = F(a2[:, None] - a1[None, :]) - F(a2[:, None] - a2[None, :]) - F(a1[:, None] - a1[None, :]) + F(a1[:, None] - a2[None, :])
    with np.errstate(divide="ignore", invalid="ignore"):
        far = np.maximum(L[:, None], L[None, :]) < 1e-3 * np.abs(D)
        A = np.where(far, L[:, None] * L[None, :] / np.where(D == 0, 1, D), G)
    np.fill_diagonal(A, 0.0)
    v = C[:, 2]
    # orthonormal bases of L^2(v) and L^2(u), u = 1/v
    return A * np.sqrt(v[None, :] / v[:, None]) / np.sqrt(L[:, None] * L[None, :])

def norm(M, it=200):
    rng = np.random.default_rng(1); x = rng.standard_normal(M.shape[1]); s = 0
    for _ in range(it):
        y = M @ x; x = M.T @ y; n = np.linalg.norm(x); x /= n
    return np.sqrt(n)

def sparse_norm(C, gens, nu):
    c = (C[:, 0] + C[:, 1]) / 2; L = C[:, 1] - C[:, 0]; v = C[:, 2]
    M = np.zeros((len(c), len(c)))
    for k in range(nu):
        for (a, l) in gens[k]:
            idx = np.where((c > a) & (c < a + l))[0]
            M[np.ix_(idx, idx)] += np.outer(np.sqrt(L[idx] / v[idx]), np.sqrt(L[idx] * v[idx])) / l
    return norm(M)

numax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
print("mode   nu cells   ||H||    ||H||/nu  ||H||/nu^1.5   ||A_S||  ||A_S||/nu^1.5   zeros (units |I|/16)")
for mode in ("good", "gamma", "mid", "shift"):
    for nu in range(2, numax + 1):
        C, gens, zr = build(nu, mode)
        h = norm(hilbert_matrix(C)); s = sparse_norm(C, gens, nu)
        print("%-6s %d %6d %8.2f %8.3f %8.3f     %8.2f %8.3f      [%.3f, %.3f]" % (mode, nu, len(C), h, h / nu, h / nu ** 1.5, s, s / nu ** 1.5, min(zr), max(zr)), flush=True)
