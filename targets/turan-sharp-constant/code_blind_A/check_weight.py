# Curated by Paata Ivanisvili
"""Numerical sanity checks of Lemma 1 of blind_reconstruction_A.md (the weight U).

U(z) = Re s(z) + log|z| - log|1+s(z)|,  s(z) = sqrt(1-z^2) with Re s > 0.
Nothing in the proof depends on this file.
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(1)


def s(z):
    # numpy's principal square root has real part >= 0; the arguments below are off the cuts
    return np.sqrt(1 - z * z + 0j)


def U(z):
    return s(z).real + np.log(np.abs(z)) - np.log(np.abs(1 + s(z)))


def G(z):
    return s(z).real - np.log(np.abs(1 + s(z)))


def dyG(z):
    return -((s(z) - 1) / z).imag


def main():
    N = 400000
    x = np.concatenate([rng.uniform(0, 5, N), 10 ** rng.uniform(-6, 4, N)])
    y = -np.concatenate([10 ** rng.uniform(-6, 1, N), 10 ** rng.uniform(-6, 4, N)])
    z = x + 1j * y

    print("1. max of U - |Im z| on random points of the lower half-plane:", np.max(U(z) - np.abs(y)))
    xr = np.linspace(1e-6, 1 - 1e-9, 200001)
    print("2. max of U on (0,1):", np.max(U(xr + 0j)))

    dxU = (s(z) / z).real
    print("3. min of d/dx U for x>0 (should be > 0):", np.min(dxU))
    print("   min of U(x+iy)-U(iy):", np.min(U(z) - U(1j * y)))

    d = dyG(z)
    print("4. range of d/dy G in the lower half-plane (should be in [-1,0]):", d.min(), d.max())

    # finite-difference check that dyG is the derivative of G
    h = 1e-5
    z0 = rng.uniform(-3, 3, 2000) - 1j * rng.uniform(0.05, 3, 2000)
    fd = (G(z0 + 1j * h) - G(z0 - 1j * h)) / (2 * h)
    print("5. max |finite difference - dyG|:", np.max(np.abs(fd - dyG(z0))))

    # Riesz density by the jump of the normal derivative; symmetric, so density = -dyG(x-i0)/pi
    xx = np.array([1.001, 1.1, 1.5, 2.0, 5.0, 50.0])
    lhs = -dyG(xx - 1e-12j) / np.pi
    rhs = np.sqrt(1 - xx ** -2.0) / np.pi
    print("6. density from the jump vs (1/pi) sqrt(1-1/x^2):", np.max(np.abs(lhs - rhs)))
    print("   sigma_0(2) * 2 pi =", 2 * np.sqrt(1 - 0.25), "(should be >= 1)")
    m = 2 * quad(lambda t: (1 - np.sqrt(1 - t ** -2.0)) / np.pi, 1, np.inf)[0] + 2 / np.pi
    print("   int (1/pi - sigma_0) dx =", m, "(should be 1 = mass of the pole)")

    # critical point identity
    for R in [1 + 1e-8, 1.001, 1.5, 3.0, 1e3, 1e9]:
        eta = 1 / np.sqrt((R - 1) * (R + 1))
        lhs = R * eta - U(np.array([-1j * eta]))[0]
        rhs = np.log(R + np.sqrt((R - 1) * (R + 1)))
        print("7. R = %-12g  R eta - U(-i eta) = %.12f   arccosh R = %.12f" % (R, lhs, rhs))

    w = 0.75 * np.sqrt(rng.uniform(0, 1, 100000)) * np.exp(2j * np.pi * rng.uniform(0, 1, 100000))
    print("8. sup |G(w)-G(0)|/|w|^2 on |w|<=3/4:", np.max(np.abs(G(w) - (1 - np.log(2))) / np.abs(w) ** 2))


if __name__ == "__main__":
    main()
