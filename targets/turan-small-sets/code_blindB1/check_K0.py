"""Numerical sanity check (evidence only) of the RF freezing bound

    sup_{t in [0,1]} | h'(t)/h(t) - sum_{|Re z_j - 1/2| <= 1} 1/(t - z_j) |  <=  13.6 (n'-1) + 3.81 sigma,

where h = sum_k c_k e^{i lam_k t}, 0 = lam_1 < ... < lam_n' = sigma, and z_j are the zeros of h with |Re z_j - 1/2| <= 1.
The left side equals sup_I |beta + R'/R| in the factorization h(z+1/2) = C e^{beta z} Q(z) R(z) with W = 1.
Zeros: recursive bisection of a box with argument-principle counts, Newton from the centre of boxes holding one zero.
"""
import sys
import numpy as np
from math import comb

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
NTRIALS = int(sys.argv[2]) if len(sys.argv) > 2 else 300


def make_h(c, lam):
    lam = np.asarray(lam, float)

    def h(z):
        return np.exp(1j * np.multiply.outer(z, lam)) @ c

    def dh(z):
        return np.exp(1j * np.multiply.outer(z, lam)) @ (1j * lam * c)

    return h, dh


def ystrip(c, lam):
    a = np.abs(c)
    Yp = max(0.0, np.log(max(a[1:].sum() / a[0], 1e-300)) / lam[1]) if a[1:].sum() > 0 else 0.0
    Ym = -max(0.0, np.log(max(a[:-1].sum() / a[-1], 1e-300)) / (lam[-1] - lam[-2]))
    return Ym - 0.3, Yp + 0.3


def ap_count(h, x0, x1, y0, y1):
    m = 400
    for _ in range(6):
        s = np.linspace(0, 1, m)
        path = np.concatenate([x0 + (x1 - x0) * s + 1j * y0, x1 + 1j * (y0 + (y1 - y0) * s),
                               x1 - (x1 - x0) * s + 1j * y1, x0 + 1j * (y1 - (y1 - y0) * s)])
        v = h(path)
        if np.min(np.abs(v)) == 0:
            return None
        d = np.angle(v[1:] / v[:-1])
        if np.max(np.abs(d)) < 0.3:
            return int(round(np.sum(d) / (2 * np.pi)))
        m *= 4
    return None


def find_zeros(h, dh, box, depth=0):
    x0, x1, y0, y1 = box
    cnt = ap_count(h, *box)
    if cnt is None:
        return None
    if cnt == 0:
        return []
    if cnt == 1:
        # contour moment: z0 = (1/2 pi i) \oint z h'/h dz over the box boundary (exact for one simple zero)
        m = 4000
        s = (np.arange(m) + 0.5) / m
        segs = [(x0 + 1j * y0, x1 + 1j * y0), (x1 + 1j * y0, x1 + 1j * y1), (x1 + 1j * y1, x0 + 1j * y1),
                (x0 + 1j * y1, x0 + 1j * y0)]
        acc = 0j
        for a, b in segs:
            zz = a + (b - a) * s
            acc += np.sum(zz * dh(zz) / h(zz)) * (b - a) / m
        z = np.array([acc / (2j * np.pi)])
        for _ in range(30):
            z = z - h(z) / dh(z)
        scale = np.max(np.abs(h(np.array([x0 + 1j * y0, x1 + 1j * y1, 0.5 * (x0 + x1) + 0.5j * (y0 + y1)]))))
        if abs(h(z)[0]) <= 1e-9 * max(scale, 1e-300) and x0 - 1e-6 <= z[0].real <= x1 + 1e-6 \
                and y0 - 1e-6 <= z[0].imag <= y1 + 1e-6:
            return [z[0]]
        if depth > 30:
            return None
    if depth > 40:
        return None
    # bisect the longer side (slightly off-centre to avoid symmetric zeros on the cut)
    if (x1 - x0) >= (y1 - y0):
        xm = x0 + (x1 - x0) * 0.5123
        A, B = (x0, xm, y0, y1), (xm, x1, y0, y1)
    else:
        ym = y0 + (y1 - y0) * 0.4877
        A, B = (x0, x1, y0, ym), (x0, x1, ym, y1)
    ra = find_zeros(h, dh, A, depth + 1)
    rb = find_zeros(h, dh, B, depth + 1)
    if ra is None or rb is None:
        return None
    return ra + rb


def test_one(c, lam):
    h, dh = make_h(c, lam)
    n, sigma = len(lam), lam[-1] - lam[0]
    Ym, Yp = ystrip(c, lam)
    if Yp - Ym > 400:
        return None
    zs = find_zeros(h, dh, (-0.5 - 0.0371, 1.5 + 0.0413, Ym, Yp))
    if zs is None:
        return None
    zs = np.array(zs)
    near = zs[np.abs(zs.real - 0.5) <= 1.0]
    t = np.linspace(0, 1, 4001) + 1e-7 * np.pi
    val = dh(t) / h(t) - (1.0 / np.subtract.outer(t, near)).sum(axis=1)
    M = np.max(np.abs(val))
    bound = 13.6 * (n - 1) + 3.81 * sigma
    langer = n - 1 + sigma / np.pi
    return M, bound, len(near), langer


if __name__ == "__main__":
    worst, wc, nt, fails = 0.0, None, 0, 0
    for trial in range(NTRIALS):
        n = int(rng.integers(2, 7))
        sigma = float(np.exp(rng.uniform(np.log(0.05), np.log(30))))
        kind = trial % 4
        lam = np.sort(np.concatenate([[0.0, sigma], rng.uniform(0, sigma, n - 2)]))
        if kind == 0:
            c = rng.normal(size=n) + 1j * rng.normal(size=n)
        elif kind == 1:
            c = np.exp(rng.uniform(-4, 4, n)) * np.exp(2j * np.pi * rng.uniform(size=n))
        elif kind == 2:  # polynomial-like: P(u_eps(t)), P with roots in/near I
            eps = sigma / (n - 1)
            lam = eps * np.arange(n)
            roots = rng.uniform(-0.5, 1.5, n - 1) + 1j * rng.normal(scale=0.3, size=n - 1)
            P = np.poly(roots)[::-1]
            c = np.zeros(n, dtype=complex)
            for k, pk in enumerate(P):
                for j in range(k + 1):
                    c[j] += pk * comb(k, j) * (-1) ** (k - j) / (1j * eps) ** k
        else:  # two clumps
            lam = np.sort(np.concatenate([[0.0, sigma], rng.uniform(0, 0.05 * sigma, (n - 2) // 2),
                                          sigma - rng.uniform(0, 0.05 * sigma, n - 2 - (n - 2) // 2)]))
            c = rng.normal(size=n) + 1j * rng.normal(size=n)
        if len(np.unique(lam)) < n or np.min(np.diff(lam)) < 1e-6:
            continue
        with np.errstate(all="ignore"):
            r = test_one(c, lam)
        if r is None:
            fails += 1
            continue
        M, bound, Nn, langer = r
        nt += 1
        if Nn > langer + 1e-9:
            print("WARNING near-zero count exceeds Langer bound", Nn, langer, kind, n, sigma)
        if M / bound > worst:
            worst, wc = M / bound, (kind, n, round(sigma, 4), round(M, 4), round(bound, 4))
    print(f"tested {nt} sums ({fails} skipped)")
    print("max ratio sup_I|h'/h - Q'/Q| / (13.6(n-1)+3.81 sigma) =", worst, " (kind,n,sigma,M,bound) =", wc)
