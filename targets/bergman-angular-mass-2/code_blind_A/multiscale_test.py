"""
Refutation attempts for Theorem 1 (p=1, beta=0) with explicit families: the share

    S(f) = int_{|arg f|<eps} |f| dA / int_D |f| dA

(A) f = f_r(z^m): mass pushed to the circle, m-fold symmetric;
(B) f = z exp(b sum_{k<K} z^{2^k}): growth at every dyadic scale (log f is a lacunary Bloch-type function);
(C) f = F(0)^alpha - F^alpha, Re F>0, F = Herglotz transform of a Cantor-type measure of depth J
    (F^alpha omits the sector around the negative axis, f vanishes at 0);
Printed: share of Sigma_eps / minimum over all rotations of the sector (the latter is the relevant quantity for a counterexample).
Equidistribution would give eps/pi, i.e. 0.25, 0.125, 0.0625.
"""
import numpy as np


def polar_grid(nr, nth, depth):
    """Radii graded geometrically to |z|=1 down to 1-|z| = 2^-depth, composite Gauss in s=1-r."""
    edges = np.concatenate([[0.0], 2.0 ** -np.arange(depth, -1, -1.0)])
    x, w = np.polynomial.legendre.leggauss(nr)
    x, w = 0.5 * (x + 1), 0.5 * w
    s = (edges[:-1, None] + np.diff(edges)[:, None] * x).ravel()
    ws = (np.diff(edges)[:, None] * w).ravel()
    r = 1 - s
    th = 2 * np.pi * np.arange(nth) / nth
    return r, ws * r * 2 * np.pi / nth, th


def shares(f, w, eps, nrot=48):
    m = np.abs(f) * w[:, None]
    tot = m.sum()
    ang = np.angle(f)
    fixed = m[np.abs(ang) < eps].sum() / tot
    # histogram of the argument weighted with |f| dA, then min over rotated sectors
    nb = 1440
    h, _ = np.histogram(ang, bins=nb, range=(-np.pi, np.pi), weights=m)
    k = max(1, int(round(2 * eps / (2 * np.pi) * nb)))
    c = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    win = c[k:k + nb] - c[:nb]
    return fixed, win.min() / tot


if __name__ == "__main__":
    np.set_printoptions(linewidth=160, precision=4)
    epss = (np.pi / 4, np.pi / 8, np.pi / 16)

    print("(A) f_r(z^m), 1-r=1e-4; columns eps = pi/4, pi/8, pi/16 (quadrature with weight |zeta|^{2/m-2})")
    r, w, th = polar_grid(10, 1 << 15, 14)
    z = r[:, None] * np.exp(1j * th)[None, :]
    for m in (1, 2, 4, 16, 256, 4096):
        out = []
        for eps in epss:
            al = 2 - 2 * eps / np.pi
            rr = 1 - 1e-4
            f = 1 - ((1 + rr * z) / (1 - rr * z)) ** al
            out.append("%.4f/%.4f" % shares(f, w * r ** (2.0 / m - 2), eps))
        print(f"   m={m:5d}  " + "  ".join(out))
    del z

    print("(B) z exp(b sum_{k<K} z^{2^k}): share of Sigma_eps / min over rotations, eps=pi/4 and pi/8;"
          " last column: mean of -log2(1-|z|) w.r.t. |f|dA")
    for K in (4, 7, 10):
        nth = 1 << (K + 5)
        r, w, th = polar_grid(10, nth, K + 4)
        z = r[:, None] * np.exp(1j * th)[None, :]
        S = np.zeros_like(z)
        zz = z.copy()
        for k in range(K):
            S += zz
            zz = zz * zz
        for b in (0.5, 1.0, 1.5, 2.0, 3.0, 1.0j, 2.0j, 1.5 + 1.5j):
            f = z * np.exp(b * S)
            a1, b1 = shares(f, w, np.pi / 4)
            a2, b2 = shares(f, w, np.pi / 8)
            mm = np.abs(f) * w[:, None]
            dep = (mm * (-np.log2(1 - r))[:, None]).sum() / mm.sum()
            print(f"   K={K:2d} b={complex(b):.1f}:  {a1:.4f} / {b1:.4f}    {a2:.4f} / {b2:.4f}    depth {dep:.2f}")

    print("(C) f = F(0)^alpha - F^alpha, F Herglotz transform of a self-similar measure (depth J, weights q,1-q on thirds);"
          " columns eps = pi/4, pi/8, pi/16")
    r, w, th = polar_grid(10, 1 << 14, 13)
    z = r[:, None] * np.exp(1j * th)[None, :]
    for J, qv in ((0, 0.5), (1, 0.5), (3, 0.5), (6, 0.5), (3, 0.8), (6, 0.8), (6, 0.95)):
        pts, wt = np.array([0.0]), np.array([1.0])
        L = 2 * np.pi
        for j in range(J):
            L /= 3
            pts = np.concatenate([pts - L, pts + L]) if j else np.array([-L, L])
            wt = np.concatenate([wt * qv, wt * (1 - qv)])
        F = np.zeros_like(z)
        rr = 1 - 2.0 ** -11
        for t0, w0 in zip(pts, wt):
            e = np.exp(-1j * t0) * rr
            F += w0 * (1 + e * z) / (1 - e * z)
        out = []
        for eps in epss:
            al = 2 - 2 * eps / np.pi
            f = 1 - F ** al
            out.append("%.4f/%.4f" % shares(f, w, eps))
        print(f"   J={J} q={qv:.2f}:  " + "  ".join(out))
