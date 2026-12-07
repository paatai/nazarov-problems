"""Numerical sanity check (evidence only) of the RF freezing bound

    sup_{t in [0,1]} | h'(t)/h(t) - sum_{|Re z_j - 1/2| <= 1} 1/(t - z_j) |  <=  13.6 (n'-1) + 3.81 sigma,

where h = sum_k c_k e^{i lam_k t}, 0 = lam_1 < ... < lam_n' = sigma, and z_j are the zeros of h with |Re z_j - 1/2| <= 1.
The left side equals sup_I |beta + R'/R| in the factorization h(z+1/2) = C e^{beta z} Q(z) R(z) with W = 1.
Zeros are located by Newton from a grid and certified by an argument-principle count on the box boundary.
"""
import numpy as np

rng = np.random.default_rng(7)


def make_h(c, lam):
    def h(z):
        return np.exp(1j * np.multiply.outer(z, lam)) @ c

    def dh(z):
        return np.exp(1j * np.multiply.outer(z, lam)) @ (1j * lam * c)

    return h, dh


def ystrip(c, lam):
    """|Im z| bounds for the zeros: for y >= Yp the lam=0 term dominates, for y <= Ym the lam=sigma term dominates."""
    a = np.abs(c)
    ys = np.linspace(-200, 200, 40001)
    top = a[0] - (np.exp(-np.multiply.outer(ys, lam[1:])) @ a[1:])
    bot = a[-1] * np.exp(-lam[-1] * ys) - (np.exp(-np.multiply.outer(ys, lam[:-1])) @ a[:-1])
    Yp = ys[np.where(top > 0)[0][0]] if np.any(top > 0) else 200
    Ym = ys[np.where(bot > 0)[0][-1]] if np.any(bot > 0) else -200
    return Ym - 0.5, Yp + 0.5


def ap_count(h, x0, x1, y0, y1, m=4000):
    """Argument-principle count on the rectangle boundary, with adaptive refinement."""
    for mm in (m, 4 * m, 16 * m):
        s = np.linspace(0, 1, mm)
        path = np.concatenate([x0 + (x1 - x0) * s + 1j * y0, x1 + 1j * (y0 + (y1 - y0) * s),
                               x1 - (x1 - x0) * s + 1j * y1, x0 + 1j * (y1 - (y1 - y0) * s)])
        v = h(path)
        d = np.angle(v[1:] / v[:-1])
        if np.max(np.abs(d)) < 0.5:
            return int(round(np.sum(d) / (2 * np.pi))), np.min(np.abs(v))
    return None, np.min(np.abs(v))


def zeros_in_box(h, dh, x0, x1, y0, y1):
    cnt, minv = ap_count(h, x0, x1, y0, y1)
    if cnt is None:
        return None, None
    found = np.array([], dtype=complex)
    for g in (40, 80, 160):
        nx, ny = g, max(g, int(g * (y1 - y0) / (x1 - x0)))
        nx, ny = min(nx, 400), min(ny, 2000)
        X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny))
        z = (X + 1j * Y).ravel()
        for _ in range(60):
            hz, dz = h(z), dh(z)
            step = np.where(np.abs(dz) > 0, hz / np.where(dz == 0, 1, dz), 0)
            step = np.clip(np.abs(step), 0, 0.5) * np.exp(1j * np.angle(step))
            z = z - step
        ok = (np.abs(h(z)) < 1e-9 * (1 + np.max(np.abs(h(np.array([0.5]))))) ) & (z.real >= x0) & (z.real <= x1) \
            & (z.imag >= y0) & (z.imag <= y1)
        cand = np.concatenate([found, z[ok]])
        uniq = []
        for w in cand:
            if all(abs(w - u) > 1e-6 for u in uniq):
                uniq.append(w)
        found = np.array(uniq)
        if len(found) == cnt:
            return found, cnt
    return found, cnt


def test_one(c, lam):
    h, dh = make_h(c, lam)
    n, sigma = len(lam), lam[-1] - lam[0]
    Ym, Yp = ystrip(c, lam)
    x0, x1 = -0.5 - 0.05, 1.5 + 0.05
    zs, cnt = zeros_in_box(h, dh, x0, x1, Ym, Yp)
    if zs is None or len(zs) != cnt:
        return None
    near = zs[np.abs(zs.real - 0.5) <= 1.0]
    t = np.linspace(0, 1, 2001) + 1e-7 * np.pi
    val = dh(t) / h(t) - (1.0 / np.subtract.outer(t, near)).sum(axis=1)
    M = np.max(np.abs(val))
    bound = 13.6 * (n - 1) + 3.81 * sigma
    langer = n - 1 + sigma / np.pi
    return M, bound, len(near), langer


worst = 0
nt = 0
fails = 0
for trial in range(600):
    n = int(rng.integers(2, 8))
    sigma = float(np.exp(rng.uniform(np.log(0.05), np.log(40))))
    kind = trial % 4
    lam = np.sort(np.concatenate([[0.0, sigma], rng.uniform(0, sigma, n - 2)]))
    if kind == 0:
        c = rng.normal(size=n) + 1j * rng.normal(size=n)
    elif kind == 1:
        c = np.exp(rng.uniform(-6, 6, n)) * np.exp(2j * np.pi * rng.uniform(size=n))
    elif kind == 2:  # polynomial-like: P(u_eps(t)) with P having roots in/near I
        eps = sigma / (n - 1)
        lam = eps * np.arange(n)
        roots = rng.uniform(-0.5, 1.5, n - 1) + 1j * rng.normal(scale=0.3, size=n - 1)
        P = np.poly(roots)[::-1]                       # coefficients, lowest degree first
        # u_eps(t) = (e^{i eps t} - 1)/(i eps); expand P(u) in powers of w = e^{i eps t}
        c = np.zeros(n, dtype=complex)
        from math import comb
        for k, pk in enumerate(P):
            for j in range(k + 1):
                c[j] += pk * comb(k, j) * (-1) ** (k - j) / (1j * eps) ** k
    else:  # two clumps of frequencies
        lam = np.sort(np.concatenate([[0.0, sigma], rng.uniform(0, 0.05 * sigma, (n - 2) // 2),
                                      sigma - rng.uniform(0, 0.05 * sigma, n - 2 - (n - 2) // 2)]))
        c = rng.normal(size=n) + 1j * rng.normal(size=n)
    if len(np.unique(lam)) < n:
        continue
    r = test_one(c, lam)
    if r is None:
        fails += 1
        continue
    M, bound, Nn, langer = r
    nt += 1
    assert Nn <= langer + 1e-9, (Nn, langer)
    if M / bound > worst:
        worst = M / bound
        wc = (kind, n, sigma, M, bound)
print(f"tested {nt} sums ({fails} skipped: zero count not certified)")
print("max ratio sup_I|h'/h - Q'/Q| / (13.6(n-1)+3.81 sigma) =", worst, " case(kind,n,sigma,M,bound) =", wc)
print("near-zero count <= n-1+sigma/pi in all certified cases: OK")
