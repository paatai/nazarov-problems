"""Hexagonal lattice Lambda = w1 (Z + tau Z), tau = e^{i pi/3}, covolume pi.
U(z) = log|theta1(a z | tau)| - (Im(a z))^2 / (pi Im tau),  a = pi / w1, is Lambda-periodic with Delta U = -2 off Lambda;
g'/g = a theta1'/theta1 + a^2 z / (pi Im tau),  w = (g'/g)' = a^2 (theta1''/theta1 - (theta1'/theta1)^2) + a^2/(pi Im tau).
Finds all critical points in a fundamental cell by Newton from a dense grid (evidence for the honeycomb realisation)."""
import numpy as np

TAU = np.exp(1j * np.pi / 3)
W1 = np.sqrt(2 * np.pi / np.sqrt(3))
A = np.pi / W1
NT = 10
_n = np.arange(NT)
_c = 2.0 * (-1.0) ** _n * np.exp(1j * np.pi * TAU * (_n + 0.5) ** 2)
_k = 2 * _n + 1


def theta(v):
    v = np.asarray(v, dtype=complex)[..., None]
    s = np.sin(_k * v); co = np.cos(_k * v)
    return (_c * s).sum(-1), (_c * _k * co).sum(-1), -(_c * _k ** 2 * s).sum(-1)


def reduce(z):
    # coordinates in the basis (W1, W1*TAU)
    t = (z / W1).imag / TAU.imag
    s = (z / W1).real - t * TAU.real
    return z - W1 * (np.round(s) + np.round(t) * TAU)


def Gw(z):
    zr = reduce(np.asarray(z, dtype=complex))
    t0, t1, t2 = theta(A * zr)
    r1 = t1 / t0
    gl = A * r1 + A ** 2 * zr / (np.pi * TAU.imag)
    G = gl - np.conj(zr)
    w = A ** 2 * (t2 / t0 - r1 ** 2) + A ** 2 / (np.pi * TAU.imag)
    return G, w


def U(z):
    zr = reduce(np.asarray(z, dtype=complex))
    t0, _, _ = theta(A * zr)
    return np.log(np.abs(t0)) - (A * zr).imag ** 2 / (np.pi * TAU.imag)


def newton(z):
    for _ in range(60):
        G, w = Gw(z)
        V = np.conj(G)
        H = np.array([[w.real - 1, -w.imag], [-w.imag, -w.real - 1]])
        try:
            d = np.linalg.solve(H, [V.real, V.imag])
        except np.linalg.LinAlgError:
            return None
        z = z - (d[0] + 1j * d[1])
        if abs(d[0] + 1j * d[1]) < 1e-13:
            break
    return z if abs(Gw(z)[0]) < 1e-9 else None


if __name__ == "__main__":
    # periodicity / consistency checks
    z = 0.31 + 0.17j
    print("periodicity:", abs(U(z + W1) - U(z)), abs(U(z + W1 * TAU) - U(z)))
    h = 1e-6
    gfd = (U(z + h) - U(z - h)) / (2 * h) + 1j * (U(z + 1j * h) - U(z - 1j * h)) / (2 * h)
    print("gradient check:", abs(np.conj(Gw(z)[0]) - gfd))
    found = []
    for s in np.linspace(0, 1, 70):
        for t in np.linspace(0, 1, 70):
            z0 = W1 * (s + t * TAU)
            if np.min(np.abs(reduce(np.array([z0]))[0] - W1 * np.array([0, 1, TAU, 1 + TAU]))) < 0.04:
                continue
            r = newton(z0)
            if r is None:
                continue
            rr = reduce(np.array([r]))[0]
            if abs(rr) < 1e-6:
                continue
            if all(abs(reduce(np.array([rr - f]))[0]) > 1e-6 for f, _ in found):
                found.append((rr, complex(Gw(rr)[1])))
    print("hexagonal lattice: distinct critical points mod Lambda (Newton from 70x70 seeds):")
    for r, w in found:
        print("  z/w1 = %s  |w| = %.6f  w = %s  type = %s" % (np.round(r / W1, 6), abs(w), np.round(w, 6),
                                                              'max' if abs(w) < 1 else 'saddle'))
