# Discrete model of the example of Statement 4(b), n = 1, m = 2, p = 2 (P = 4), u = 1.
# Cells: the two sides of the core, shells around z_i = s_i inside B_i (one cell per octave and side),
# a few cells in U_i \ B_i, geometric cells at infinity. Only the non-local part of the form is used
# (max_j |x-y_j| >= c0 d(x)); its norm is bounded below by alternating maximization.
# Kernels: D(v) = (v2-v1)/|v|^3 (vanishes at (u,u)) and R(v) = v1/|v|^3 (does not vanish at (u,u)).
import numpy as np, math, sys

p, P, n = 2.0, 4.0, 1

def cells(L):
    s = lambda i: 2.0 ** (-i) / 8
    i0 = math.ceil(2 * math.log2(L)); Lp = L - i0; kap = L ** -2.0
    out = []                      # (left end, right end, sigma, w, d)
    def add(a, b, sig, d):
        out.append((a, b, sig, sig ** (1 - P), d))
    sig0 = lambda r: max(min(r, 1.0), s(L)) ** -1.0 / L
    sL = s(L)
    add(-sL / 4, 0, 1 / sL, sL); add(0, sL / 4, 1 / sL, sL)
    for sg in (1, -1):
        add(*sorted((sg * sL / 4, sg * 0.75 * sL)), sig0(sL), sL)
    for i in range(L + 1):
        si = s(i); sg0 = sig0(si)
        for a, b in ((-1.5 * si, -1.1 * si), (-1.1 * si, -0.75 * si), (1.125 * si, 1.3 * si), (1.3 * si, 1.5 * si), (0.75 * si, 0.875 * si)):
            add(a, b, sg0, si)
        if i > Lp:
            add(0.875 * si, si, sg0, si); add(si, 1.125 * si, sg0, si)
            continue
        ns = math.ceil(math.log2(1 / kap))
        e = [2.0 ** (-k) for k in range(ns)] + [kap]
        for k in range(ns):
            rho = math.sqrt(e[k] * e[k + 1]); sig = sg0 * rho ** ((n + p / 2) / (P - 1))
            for sg in (1, -1):
                a, b = sorted((si + sg * e[k] * si / 8, si + sg * e[k + 1] * si / 8))
                add(a, b, sig, rho * si / 8 + kap * si)
        add(si - kap * si / 8, si + kap * si / 8, sg0 * kap ** ((n + p / 2) / (P - 1)), kap * si)
    r = 1.5 * s(0)
    while r < 2 ** 8:
        for sg in (1, -1):
            a, b = sorted((sg * r, sg * 2 * r)); add(a, b, sig0(r * 1.4), 1.4 * r)
        r *= 2
    return np.array(sorted(out)), Lp

def norm(ker, X, sm, wm, d, c0=0.25, starts=3, it=60, core=None):
    M = len(X); v = X[:, None] - X[None, :]
    K = np.empty((M, M, M), dtype=np.float32)
    for a in range(M):
        v1 = v[a][:, None]; v2 = v[a][None, :]
        r = np.sqrt(v1 ** 2 + v2 ** 2); ok = np.maximum(abs(v1), abs(v2)) >= c0 * d[a]
        with np.errstate(all='ignore'):
            K[a] = np.where(ok & (r > 0), ker(v1, v2) / r ** 3, 0) * (wm[a] ** 0.5)
    best = 0      # g is taken in L^2(w), f1 and f2 in L^P(sigma)
    rng = np.random.default_rng(1)
    for st in range(starts):
        f1 = np.where(core, 1.0, 0.01) * rng.random(M) if st == 0 else rng.random(M)
        f2 = np.where(core, 1.0, 0.01) * rng.random(M) if st == 0 else rng.random(M)
        nr = lambda f: f / (np.sum(abs(f) ** P * sm)) ** (1 / P)
        f1, f2 = nr(f1), nr(f2)
        for _ in range(it):
            A2 = np.tensordot(K, (f2 * sm).astype(np.float32), axes=([2], [0])).astype(float)   # x, y1
            T = A2 @ (f1 * sm); g = T / np.linalg.norm(T)
            h = g @ A2; f1 = nr(np.sign(h) * abs(h) ** (1 / (P - 1)))
            A1 = np.tensordot(K, (f1 * sm).astype(np.float32), axes=([1], [0])).astype(float)   # x, y2
            T = A1 @ (f2 * sm); g = T / np.linalg.norm(T)
            h = g @ A1; f2 = nr(np.sign(h) * abs(h) ** (1 / (P - 1)))
        best = max(best, np.linalg.norm(A1 @ (f2 * sm)))
    return best

print(" L  L'   cells    [w]/L^5    |A|/L^3 (lower)   |D|/L^2    |R|/L^3")
for L in map(int, sys.argv[1:]):
    c, Lp = cells(L); a, b, sig, w, d = c.T
    len_ = b - a; X = (a + b) / 2; sm = sig * len_; wm = w * len_
    assert np.allclose(a[1:], b[:-1], rtol=1e-6, atol=1e-15)
    cs, cw = np.r_[0, np.cumsum(sm)], np.r_[0, np.cumsum(wm)]; ends = np.r_[a, b[-1]]
    le = ends[None, :] - ends[:, None]
    with np.errstate(all='ignore'):
        aq = np.where(le > 0, (cw[None, :] - cw[:, None]) / le * ((cs[None, :] - cs[:, None]) / le) ** (P - 1), 0)
    core = sig == sig.max(); m0 = sm[core].sum()
    A = np.zeros(len(X)); x0 = 1 / 3
    for i in range(Lp + 1):
        k = math.floor(x0 * 2 ** i); lo, hi = k / 2 ** i - x0, (k + 1) / 2 ** i - x0
        A += ((X > lo) & (X < hi)) * (m0 * 2 ** i) ** 2
    nA = math.sqrt(np.sum(A ** 2 * wm)) / m0 ** (2 / P)
    nD = norm(lambda s, t: t - s, X, sm, wm, d, core=core); nR = norm(lambda s, t: s + 0 * t, X, sm, wm, d, core=core)
    print(f"{L:2d} {Lp:3d}  {len(X):5d}   {aq.max()/L**5:9.4g}   {nA/L**3:12.4g}   {nD/L**2:10.4g} {nR/L**3:10.4g}", flush=True)
