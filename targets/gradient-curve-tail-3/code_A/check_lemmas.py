# Curated by Paata Ivanisvili
# Numerical sanity checks (evidence only, not part of the proof) for targets/gradient-curve-tail-3:
#  (1) formula (3.1) and the inequality of Lemma 1, |grad V|^2 <= 3.5*(0.5*log(rho*)-V), for random GEFs;
#  (2) Lemma 5/7: largest length of a gradient curve of W0 inside the unit disc, against the degree parameter.
import numpy as np
from math import lgamma

rng = np.random.default_rng(12345)
KMAX = 260


def gef():
    return (rng.normal(size=KMAX) + 1j * rng.normal(size=KMAX)) / np.sqrt(2)


LG = np.array([lgamma(k + 1) for k in range(KMAX)])


def fflat(xi, z):
    """f(z) exp(-|z|^2/2) for an array z."""
    z = np.asarray(z, dtype=complex)
    r = np.abs(z)
    th = np.angle(z)
    k = np.arange(KMAX)
    with np.errstate(divide="ignore"):
        lr = np.where(r > 0, np.log(np.maximum(r, 1e-300)), -700.0)
    expo = k * lr[..., None] - 0.5 * LG - 0.5 * (r ** 2)[..., None]
    return np.sum(xi * np.exp(expo + 1j * k * th[..., None]), axis=-1)


# quadrature nodes for the Gaussian averages in (3.1): Gauss-Hermite product rule
nodes, weights = np.polynomial.hermite.hermgauss(60)
GX, GY = np.meshgrid(nodes, nodes)
GW = np.outer(weights, weights)


def rho_q(xi, z, s):
    """(1/(pi q)) int |f^flat(z+zeta)|^2 exp(-s|zeta|^2), s = 1/q-1."""
    q = 1 / (1 + s)
    zeta = (GX + 1j * GY) / np.sqrt(s)
    vals = np.abs(fflat(xi, z + zeta)) ** 2
    return np.sum(vals * GW) / s / (np.pi * q)


def test_lemma1(n=40):
    worst = 0
    for _ in range(n):
        xi = gef()
        # make some of them "deep" near a random point: kill low modes
        m = rng.integers(0, 25)
        xi[:m] *= 10.0 ** (-rng.integers(0, 8))
        z = 1.5 * (rng.normal() + 1j * rng.normal())
        h = 1e-4
        V = lambda w: 0.5 * np.log(rho_q(xi, w, 1.0))
        g = np.hypot((V(z + h) - V(z - h)) / (2 * h), (V(z + 1j * h) - V(z - 1j * h)) / (2 * h))
        b = 0.5 * np.log(rho_q(xi, z, 0.5))
        worst = max(worst, g ** 2 / (3.5 * (b - V(z)) + 1e-12))
    print("Lemma 1: max of |grad V|^2 / (3.5 (b-V)) over", n, "samples:", round(worst, 4), "(must be <= 1)")
    # check of (3.1) at z = 0
    xi = gef()
    k = np.arange(KMAX)
    print("(3.1) at 0:", rho_q(xi, 0.0, 1.0), np.sum(0.5 ** k * np.abs(xi) ** 2))


def curve_length(L, z0, zeros, step=2e-3, nmax=40000):
    """length inside the unit disc of the gradient curve through z0 (both directions), unit-speed RK4."""
    total = 0.0

    def field(z, sgn):
        g = np.conj(L(z)) - z
        a = abs(g)
        return sgn * g / a if a > 0 else 0

    for sgn in (1, -1):
        z = z0
        for _ in range(nmax):
            st = step
            if len(zeros):
                st = min(step, 0.2 * np.min(np.abs(zeros - z)) + 1e-7)
            k1 = field(z, sgn); k2 = field(z + st * k1 / 2, sgn)
            k3 = field(z + st * k2 / 2, sgn); k4 = field(z + st * k3, sgn)
            zn = z + st * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            if abs(zn) > 1.0 or abs(zn - z) < 0.3 * st:
                break
            total += abs(zn - z)
            z = zn
            if len(zeros) and np.min(np.abs(zeros - z)) < 1e-3:
                break
    return total


def test_lengths():
    print("Lengths of gradient curves in the unit disc (random rational potentials):")
    for n in (0, 2, 5, 10, 20, 40):
        worst = 0
        for _ in range(4):
            zeros = np.sqrt(rng.random(n)) * 1.5 * np.exp(2j * np.pi * rng.random(n)) if n else np.array([])
            q = (rng.normal(size=4) + 1j * rng.normal(size=4)) * 3.0 ** (-np.arange(4)) * (1 + n)

            def L(z, zeros=zeros, q=q):
                return (np.sum(1 / (z - zeros)) if len(zeros) else 0) + np.polyval(q[::-1], z)
            for _ in range(12):
                z0 = np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
                worst = max(worst, curve_length(L, z0, zeros))
        print("  number of zeros %3d: longest curve found %.3f" % (n, worst))


if __name__ == "__main__":
    test_lemma1()
    test_lengths()
