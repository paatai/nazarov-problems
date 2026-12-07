"""Independent direct computation of L and L~ for a centred ellipse with semi-axes X (along u=(cos phi, sin phi)) and Y (along v).

L : for x_1 = m the lattice points form one interval n_lo(m)..n_hi(m) (solve the quadratic); on a midpoint grid of xi_2 in [0,1/2]
    (|D(-xi)| = |D(xi)|), S_m(xi_2) = sum_n e(n xi_2) in closed form, then an oversampled FFT in xi_1; mean of |D|, times 2 halves.
L~: L~ = int_{T(Q)} |J_1(2 pi |z|)|/|z| dz = int_0^{2pi} G(rho(w)) dw, T xi = (X xi.u, Y xi.v), rho = radial function of the
    parallelogram T(Q), G(R) = int_0^R |J_1(2 pi r)| dr (tabulated by Gauss-Legendre between consecutive zeros of J_1(2 pi r)).
Usage: python3 rot_direct.py over Y A_list phi
"""
import sys
import numpy as np
from scipy.special import j1
from direct import j1_zeros_r


def columns(X, Y, phi):
    c, s = np.cos(phi), np.sin(phi)
    al = s * s / X ** 2 + c * c / Y ** 2
    be = c * s / X ** 2 - s * c / Y ** 2
    ga = c * c / X ** 2 + s * s / Y ** 2
    mmax = int(np.floor(np.sqrt(al / (al * ga - be * be))))
    m = np.arange(-mmax, mmax + 1)
    disc = be * be * m * m - al * (ga * m * m - 1.0)
    disc = np.maximum(disc, 0.0)
    lo = np.ceil((-be * m - np.sqrt(disc)) / al - 1e-12).astype(np.int64)
    hi = np.floor((-be * m + np.sqrt(disc)) / al + 1e-12).astype(np.int64)
    return m, lo, hi


def L_direct(X, Y, phi, over=8, chunk=32):
    m, lo, hi = columns(X, Y, phi)
    N = np.maximum(hi - lo + 1, 0)
    ctr = 0.5 * (lo + hi)
    nspan = int(max(np.abs(lo).max(), np.abs(hi).max()))
    n2 = int(over * (nspan + 2))
    x2 = (np.arange(n2) + 0.5) / (2 * n2)
    nf = 1
    while nf < over * len(m):
        nf *= 2
    total = 0.0
    for i in range(0, n2, chunk):
        xx = x2[i:i + chunk][:, None]
        S = np.exp(2j * np.pi * ctr[None, :] * xx) * np.sin(np.pi * N[None, :] * xx) / np.sin(np.pi * xx)
        buf = np.zeros((S.shape[0], nf), dtype=complex)
        buf[:, :len(m)] = S
        F = np.fft.fft(buf, axis=1)
        total += np.abs(F).mean(axis=1).sum()
    return total / n2, len(m), n2, nf


def G_table(Rmax):
    xg, wg = np.polynomial.legendre.leggauss(24)
    edges = np.unique(np.concatenate([[0.0, Rmax], j1_zeros_r(Rmax)]))
    lo, hi = edges[:-1], edges[1:]
    r = (0.5 * (hi - lo))[:, None] * xg[None, :] + (0.5 * (hi + lo))[:, None]
    w = (0.5 * (hi - lo))[:, None] * wg[None, :]
    panel = (w * np.abs(j1(2 * np.pi * r))).sum(axis=1)
    cum = np.concatenate([[0.0], np.cumsum(panel)])
    return edges, cum


def G_eval(R, edges, cum):
    k = np.clip(np.searchsorted(edges, R, side="right") - 1, 0, len(edges) - 2)
    xg, wg = np.polynomial.legendre.leggauss(24)
    out = cum[k].copy()
    a = edges[k]
    for i in range(len(R)):
        if R[i] > a[i]:
            r = 0.5 * (R[i] - a[i]) * xg + 0.5 * (R[i] + a[i])
            out[i] += 0.5 * (R[i] - a[i]) * np.sum(wg * np.abs(j1(2 * np.pi * r)))
    return out


def Ltilde(X, Y, phi, nodes=64):
    c, s = np.cos(phi), np.sin(phi)
    T = np.array([[X * c, X * s], [-Y * s, Y * c]])
    Ti = np.linalg.inv(T)
    corners = np.array([[0.5, 0.5], [-0.5, 0.5], [-0.5, -0.5], [0.5, -0.5]]) @ T.T
    angs = np.sort(np.mod(np.arctan2(corners[:, 1], corners[:, 0]), 2 * np.pi))
    angs = np.concatenate([angs, [angs[0] + 2 * np.pi]])
    Rmax = 0.5 * (np.abs(T).sum(axis=1)).max() * 1.5
    edges, cum = G_table(Rmax)
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    tot = 0.0
    for a0, a1 in zip(angs[:-1], angs[1:]):
        # split each edge-angle range into sub-panels for accuracy
        sub = np.linspace(a0, a1, 9)
        for b0, b1 in zip(sub[:-1], sub[1:]):
            w = 0.5 * (b1 - b0) * wg
            th = 0.5 * (b1 - b0) * xg + 0.5 * (b1 + b0)
            om = np.stack([np.cos(th), np.sin(th)])
            v = Ti @ om
            rho = 0.5 / np.abs(v).max(axis=0)
            tot += np.sum(w * G_eval(rho, edges, cum))
    return tot


if __name__ == "__main__":
    over = int(sys.argv[1])
    Y = float(sys.argv[2])
    As = [float(v) for v in sys.argv[3].split(",")]
    phi = float(sys.argv[4])
    for A in As:
        X = A * Y
        L, nm, n2, nf = L_direct(X, Y, phi, over=over)
        Lt = Ltilde(X, Y, phi)
        print(f"phi={phi:.4f} a/b={A:5.1f} Y={Y:7.2f}  L={L:10.4f}  Lt={Lt:10.4f}  L/Lt={L/Lt:7.4f}  L/sqrtY={L/np.sqrt(Y):7.4f}  "
              f"Lt/sqrtY={Lt/np.sqrt(Y):7.4f}  [cols={nm}, xi2 nodes={n2}, fft={nf}]", flush=True)
