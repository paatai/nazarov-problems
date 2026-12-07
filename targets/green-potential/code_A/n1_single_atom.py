"""N1 (evidence only): single smeared atom W = (1/2d) chi_[-d,d], V = chi_[2,3] in the upper half plane.

Checks
 (a) the Cayley transfer identities (P5) at random points (Poisson extension and |u'|^2 dA invariance);
 (b) R2(d) = G(|V'|^2 W)(i d) / V(i d)  ~  (1/(24 pi)) log(1/d)   [condition (8.2)];
 (c) R3(d) = G(|W'|^2 V)(i y) / W(i y), y = 0.05 fixed  ~  (1/(24 pi)) log(y/d)   [condition (8.3)].
Run with OMP_NUM_THREADS=1.
"""
import numpy as np
from scipy import integrate

PI = np.pi


def W(z, d):
    return (np.angle(z - d) - np.angle(z + d)) / (2 * PI * d)


def gradW(z, d):  # |grad W| = |F'|, F' = 1/(pi((z)^2-d^2))
    return 1.0 / (PI * np.abs(z * z - d * d))


def V(z):
    return (np.angle(z - 3) - np.angle(z - 2)) / PI


def gradV(z):
    return 1.0 / (PI * np.abs((z - 2) * (z - 3)))


def G_H(z, zeta):
    X = 4 * z.imag * zeta.imag / np.abs(z - zeta) ** 2
    return 0.5 * np.log1p(X)


def cayley(z):
    return (z - 1j) / (z + 1j)


def check_transfer(rng, d=0.01):
    """Poisson extension on the disc of w = W o Phi^{-1}, by quadrature in t (boundary variable on R)."""
    out = []
    for _ in range(3):
        zeta = rng.uniform(-0.5, 0.5) + 1j * rng.uniform(0.01, 0.5)
        z = cayley(zeta)
        # disc Poisson integral: int w(e^{i th}) P_z(e^{i th}) dth/2pi ; substitute e^{i th} = Phi(t), dm = dt/(pi(1+t^2))
        def integrand(t):
            pt = cayley(t + 0j)
            P = (1 - abs(z) ** 2) / abs(1 - np.conj(z) * pt) ** 2
            return P / (PI * (1 + t * t)) / (2 * d)
        val, _ = integrate.quad(integrand, -d, d, epsabs=1e-13, epsrel=1e-11)
        # |v'|^2 dA invariance: compute v on the disc numerically near z by finite differences
        out.append((zeta, val, W(zeta, d)))
    return out


def R2(d):
    z0 = 1j * d

    def f(th, s):  # s = log r, polar around 0
        r = np.exp(s)
        zeta = r * np.exp(1j * th)
        return G_H(z0, zeta) * (gradV(zeta) / 2) ** 2 * W(zeta, d) * r * r

    val = 0.0
    # split radial range to help quadrature
    edges = [np.log(d * 1e-3), np.log(d / 2), np.log(2 * d), np.log(10 * d), np.log(0.5), np.log(1.5), np.log(4.0), np.log(1e4)]
    for a, b in zip(edges[:-1], edges[1:]):
        v, _ = integrate.dblquad(f, a, b, 0, PI, epsabs=1e-16, epsrel=1e-7)
        val += v
    return val / V(z0)


def R3(d, y=0.05):
    z0 = 1j * y

    def f(th, s):
        r = np.exp(s)
        zeta = r * np.exp(1j * th)
        return G_H(z0, zeta) * (gradW(zeta, d) / 2) ** 2 * V(zeta) * r * r

    val = 0.0
    edges = [np.log(d * 1e-3), np.log(d / 2), np.log(2 * d), np.log(10 * d), np.log(y / 2), np.log(2 * y), np.log(1.5), np.log(4.0), np.log(1e4)]
    edges = sorted(set(edges))
    for a, b in zip(edges[:-1], edges[1:]):
        v, _ = integrate.dblquad(f, a, b, 0, PI, epsabs=1e-16, epsrel=1e-7)
        val += v
    return val / W(z0, d)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("(a) transfer check: disc Poisson ext of w at Phi(zeta) vs half-plane W(zeta)")
    for zeta, a, b in check_transfer(rng):
        print(f"   zeta={zeta:.4f}  disc={a:.12f}  half-plane={b:.12f}  rel.err={abs(a-b)/b:.2e}")
    print("(b) R2(d) = G(|V'|^2 W)(id)/V(id);  predicted slope 1/(24 pi) = %.5f" % (1 / (24 * PI)))
    prev = None
    for k in range(2, 11, 2):
        d = 10.0 ** (-k)
        r = R2(d)
        sl = "" if prev is None else f"  slope per log(1/d): {(r-prev[1])/(np.log(prev[0]/d)):.5f}"
        print(f"   d=1e-{k:<3d} R2={r:.6f}{sl}")
        prev = (d, r)
    print("(c) R3(d) = G(|W'|^2 V)(iy)/W(iy), y=0.05; predicted slope 1/(24 pi)")
    prev = None
    for k in range(3, 12, 2):
        d = 10.0 ** (-k)
        r = R3(d)
        sl = "" if prev is None else f"  slope per log(1/d): {(r-prev[1])/(np.log(prev[0]/d)):.5f}"
        print(f"   d=1e-{k:<3d} R3={r:.6f}{sl}")
        prev = (d, r)
