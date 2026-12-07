"""Neumann potential with a boundary outlet on an arbitrary smooth Jordan domain, by a single-layer Nystrom method.
U = log|z-a0| - |z|^2/2 + S sigma,  (-pi + K') sigma = -d_n(log|z-a0| - |z|^2/2),  |D| = pi/2.
Searches for interior local maxima of U (grid, away from a boundary layer) and compares with the boundary maximum.
usage: neumann_bie.py mode seed n     (mode = random | designed)"""
import numpy as np, sys


def smooth_polygon(V, N, keep):
    V = np.asarray(V, dtype=complex)
    seg = np.abs(np.diff(np.r_[V, V[:1]]))
    s = np.r_[0, np.cumsum(seg)]
    u = np.linspace(0, s[-1], 4096, endpoint=False)
    P = np.interp(u, s, np.r_[V.real, V[0].real]) + 1j * np.interp(u, s, np.r_[V.imag, V[0].imag])
    F = np.fft.fft(P) / P.size
    k = np.fft.fftfreq(P.size, 1.0 / P.size)
    F[np.abs(k) > keep] = 0
    t = 2 * np.pi * np.arange(N) / N
    kk = k[np.abs(k) <= keep]
    FF = F[np.abs(k) <= keep]
    E = np.exp(1j * np.outer(t, kk))
    return E @ FF, E @ (1j * kk * FF), E @ (-(kk ** 2) * FF)


def fourier_curve(c, N):
    t = 2 * np.pi * np.arange(N) / N
    z = np.zeros(N, complex); dz = np.zeros(N, complex); d2z = np.zeros(N, complex)
    for k, ck in c.items():
        e = np.exp(1j * k * t)
        z += ck * e; dz += 1j * k * ck * e; d2z += -(k ** 2) * ck * e
    return z, dz, d2z


def is_simple(z):
    a = z; b = np.roll(z, -1); n = z.size
    step = max(1, n // 400)
    idx = np.arange(0, n, step)
    A, B = a[idx], b[idx]
    def orient(p, q, r):
        return np.sign(((q - p).conjugate() * (r - p)).imag)
    for i in range(idx.size):
        j = np.arange(idx.size)
        m = (np.abs(j - i) > 1) & (np.abs(j - i) < idx.size - 1)
        p, q = A[i], B[i] if step == 1 else A[(i + 1) % idx.size]
        Bj = np.roll(A, -1)
        o1 = orient(p, q, A[m]); o2 = orient(p, q, Bj[m])
        o3 = orient(A[m], Bj[m], p); o4 = orient(A[m], Bj[m], q)
        if np.any((o1 * o2 < 0) & (o3 * o4 < 0)):
            return False
    return True


def prepare(z, dz, d2z):
    area = 0.5 * np.sum((z.conjugate() * dz).imag) * 2 * np.pi / z.size
    if area < 0:
        z, dz, d2z = z[::-1].copy(), -dz[::-1].copy(), d2z[::-1].copy()
        area = -area
    lam = np.sqrt((np.pi / 2) / area)
    return lam * z, lam * dz, lam * d2z


def solve(z, dz, d2z, j0):
    N = z.size
    sp = np.abs(dz); tau = dz / sp; n = -1j * tau
    kap = (dz.conjugate() * d2z).imag / sp ** 3
    w = sp * 2 * np.pi / N
    a0 = z[j0]
    d = z - a0
    with np.errstate(divide='ignore', invalid='ignore'):
        dnlog = (n.conjugate() * d).real / np.abs(d) ** 2
    dnlog[j0] = kap[j0] / 2
    g = -(dnlog - (n.conjugate() * z).real)
    Z = z[:, None] - z[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        K = (n.conjugate()[:, None] * Z).real / np.abs(Z) ** 2
    K[np.arange(N), np.arange(N)] = kap / 2
    A = -np.pi * np.eye(N) + K * w[None, :]
    sig = np.linalg.lstsq(A, g, rcond=None)[0]
    resid = np.abs(A @ sig - g).max()
    return dict(z=z, n=n, w=w, sig=sig, a0=a0, sp=sp, resid=resid, fluxerr=abs(np.sum(g * w)))


def U_at(S, X):
    X = np.asarray(X)
    h = np.zeros(X.shape)
    for j in range(0, S['z'].size, 200):
        zz = S['z'][j:j + 200]; ww = (S['sig'] * S['w'])[j:j + 200]
        h += np.sum(np.log(np.abs(X[..., None] - zz)) * ww, axis=-1)
    return np.log(np.abs(X - S['a0'])) - np.abs(X) ** 2 / 2 + h


def inside(z, X):
    x, y = X.real, X.imag
    xi, yi = z.real, z.imag
    xj, yj = np.roll(xi, 1), np.roll(yi, 1)
    c = np.zeros(X.shape, bool)
    for a, b, cc, dd in zip(xi, yi, xj, yj):
        m = ((b > y) != (dd > y)) & (x < (cc - a) * (y - b) / (dd - b + 1e-300) + a)
        c ^= m
    return c


def analyse(S, ng=150):
    z = S['z']; hs = np.max(S['sp']) * 2 * np.pi / z.size
    dmin = 6 * hs
    xs = np.linspace(z.real.min(), z.real.max(), ng); ys = np.linspace(z.imag.min(), z.imag.max(), ng)
    Xg = xs[None, :] + 1j * ys[:, None]
    ins = inside(z, Xg)
    dist = np.min(np.abs(Xg[..., None] - z[::4]), axis=-1)
    ok = ins & (dist > dmin)
    Ug = np.full(Xg.shape, -np.inf)
    Ug[ok] = U_at(S, Xg[ok])
    lay = z - dmin * S['n']
    Ub = U_at(S, lay)
    nloc = 0; locs = []
    for i in range(1, ng - 1):
        for j in range(1, ng - 1):
            if not ok[i, j]:
                continue
            nb = Ug[i - 1:i + 2, j - 1:j + 2]
            if np.all(np.isfinite(nb)) and Ug[i, j] >= nb.max():
                nloc += 1; locs.append((Xg[i, j], Ug[i, j]))
    return np.max(Ug[ok]) - np.max(Ub), nloc, locs, int(np.argmax(Ub))


DESIGNS = {
    'mushroom': [(-0.25, -1.5), (0.25, -1.5), (0.25, 0.2), (1.6, 0.2), (1.8, 0.8), (0.0, 1.4), (-1.8, 0.8), (-1.6, 0.2),
                 (-0.25, 0.2)],
    'heart': [(0, -1.6), (1.4, 0.0), (1.3, 1.0), (0.6, 1.3), (0.0, 0.7), (-0.6, 1.3), (-1.3, 1.0), (-1.4, 0.0)],
    'C': [(1.0, -0.9), (-0.3, -1.2), (-1.2, -0.4), (-1.2, 0.4), (-0.3, 1.2), (1.0, 0.9), (1.0, 0.45), (-0.1, 0.6),
          (-0.6, 0.0), (-0.1, -0.6), (1.0, -0.45)],
    'comb': [(-1.5, -0.4), (1.5, -0.4), (1.5, 1.2), (1.1, 1.2), (1.1, 0.2), (0.7, 0.2), (0.7, 1.2), (0.3, 1.2), (0.3, 0.2),
             (-0.1, 0.2), (-0.1, 1.2), (-0.5, 1.2), (-0.5, 0.2), (-0.9, 0.2), (-0.9, 1.2), (-1.5, 1.2)],
    'dent': [(0, -1.2), (1.0, -0.6), (1.1, 0.6), (0.4, 1.1), (0.0, 0.45), (-0.4, 1.1), (-1.1, 0.6), (-1.0, -0.6)],
    'L': [(-1, -1), (1.2, -1), (1.2, -0.3), (-0.3, -0.3), (-0.3, 1.2), (-1, 1.2)],
}

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); ntr = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    N = 640
    worst = -np.inf; flagged = 0; done = 0
    shapes = []
    if mode == 'designed':
        for name, V in DESIGNS.items():
            z, dz, d2z = smooth_polygon([complex(*v) for v in V], N, keep=40)
            shapes.append((name, z, dz, d2z))
    else:
        for it in range(ntr):
            K = rng.integers(3, 9)
            amp = rng.uniform(0.1, 0.45)
            c = {1: 1.0}
            for k in range(2, K + 1):
                c[k] = amp * (rng.normal() + 1j * rng.normal()) / k
                c[-k + 2] = amp * (rng.normal() + 1j * rng.normal()) / k if k > 2 else c.get(0, 0)
            z, dz, d2z = fourier_curve(c, N)
            shapes.append(("rnd%d" % it, z, dz, d2z))
    for name, z, dz, d2z in shapes:
        if np.min(np.abs(dz)) < 1e-3 or not is_simple(z):
            continue
        z, dz, d2z = prepare(z, dz, d2z)
        for j0 in range(0, N, N // (16 if mode == 'designed' else 6)):
            S = solve(z, dz, d2z, j0)
            ex, nloc, locs, jb = analyse(S, ng=110)
            done += 1
            worst = max(worst, ex)
            if nloc > 0 or ex > 0:
                flagged += 1
                print("%s a0-index %d: interior max - boundary-layer max = %.3e, interior local maxima %d at %s; resid %.1e" % (
                    name, j0, ex, nloc, [(np.round(p, 3), round(float(u), 4)) for p, u in locs[:3]], S['resid']), flush=True)
    print("done: %d (shape, outlet) pairs; max(interior max - layer max) = %.3e; flagged %d" % (done, worst, flagged))
