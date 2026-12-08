"""Sampled checks of the exact models (Proposition E) and of the Helmholtz polynomials (Lemma 7.2).

(1) h(z) = z (1 + b (zbar/z)^n)^(1/n): h^n = z^n + b zbar^n, Beltrami coefficient b (zbar/z)^(n-1)
    (central differences), the derivative formula for the angle map, and bi-Lipschitz ratios
    |h(z1)-h(z2)|/|z1-z2| on random pairs, compared with L_b = (1+|b|)/(1-|b|).
(2) h(z) = z + Log(1 + b (L/conj L) e^{-2i Im(L z)})/L: Beltrami coefficient b e^{-2i Im(L z)},
    bi-Lipschitz ratios.
(3) Constants of Lemma 4.1 for the two models.
(4) Helmholtz polynomials z^j E_j(|z|^2): the Bessel identities and Delta + lambda = 0 by finite
    differences (5-point stencil with Richardson extrapolation).
Evidence only; run:  python3 exact_models.py > exact_models_output.txt
"""
import math
import time

import numpy as np
from scipy.special import iv, jv

rng = np.random.default_rng(12082026)


def beltrami(f, z, h=1e-6):
    fx = (f(z + h) - f(z - h)) / (2 * h)
    fy = (f(z + 1j * h) - f(z - 1j * h)) / (2 * h)
    return (fx + 1j * fy) / (fx - 1j * fy)


def ratio_range(f, n_pairs=200000):
    z1 = (rng.uniform(-2, 2, n_pairs) + 1j * rng.uniform(-2, 2, n_pairs))
    scale = 10.0 ** rng.uniform(-6, 0.5, n_pairs)
    z2 = z1 + scale * np.exp(2j * np.pi * rng.uniform(size=n_pairs))
    r = np.abs(f(z1) - f(z2)) / np.abs(z1 - z2)
    return r.min(), r.max()


def teich(n, b):
    def h(z):
        z = np.asarray(z, dtype=complex)
        return z * (1 + b * (np.conj(z) / z) ** n) ** (1.0 / n)
    return h


def plane_wave(lam, b):
    bp = b * lam / np.conj(lam)

    def h(z):
        z = np.asarray(z, dtype=complex)
        return z + np.log(1 + bp * np.exp(-2j * np.imag(lam * z))) / lam
    return h


def E(j, lam, t, terms=80):
    s, term = 0.0, 1.0
    for k in range(terms):
        if k > 0:
            term *= (-lam * t / 4) / (k * (j + k))
        s += term
    return s


def main():
    t0 = time.time()
    print("(1) h(z) = z (1 + b (zbar/z)^n)^(1/n)")
    for n in [1, 2, 3, 5, 10, 50]:
        for b in [0.3, 0.6 * np.exp(1j), 0.9j]:
            h = teich(n, b)
            z = rng.uniform(-1, 1, 2000) + 1j * rng.uniform(-1, 1, 2000)
            e1 = np.max(np.abs(h(z) ** n - (z ** n + b * np.conj(z) ** n)) / np.abs(z) ** n)
            e2 = np.max(np.abs(beltrami(h, z) - b * (np.conj(z) / z) ** (n - 1)))
            th = rng.uniform(0, 2 * np.pi, 2000)
            dth = 1e-6
            der = (np.angle(h(np.exp(1j * (th + dth))) / h(np.exp(1j * (th - dth))))) / (2 * dth)
            w = b * np.exp(-2j * n * th)
            e3 = np.max(np.abs(der - (1 - abs(b) ** 2) / np.abs(1 + w) ** 2))
            lo, hi = ratio_range(h)
            Lb = (1 + abs(b)) / (1 - abs(b))
            print(f"n={n:2d} |b|={abs(b):.1f}: max|h^n-(z^n+b zbar^n)|/|z|^n={e1:.1e}  max|mu-b(zbar/z)^(n-1)|={e2:.1e}"
                  f"  angle-map derivative err={e3:.1e}  ratios in [{lo:.4f},{hi:.4f}]  [1/L_b,L_b]=[{1 / Lb:.4f},{Lb:.4f}]")
    print()
    print("(2) h(z) = z + Log(1 + b (L/conj L) exp(-2i Im(L z)))/L")
    for lam in [1.0, 5j, 20 * np.exp(0.3j), 100.0]:
        for b in [0.3, 0.6j, 0.9]:
            h = plane_wave(lam, b)
            z = rng.uniform(-1, 1, 2000) + 1j * rng.uniform(-1, 1, 2000)
            hstep = 1e-6 / max(1.0, abs(lam))
            e2 = np.max(np.abs(beltrami(h, z, hstep) - b * np.exp(-2j * np.imag(lam * z))))
            lo, hi = ratio_range(h)
            Lb = (1 + abs(b)) / (1 - abs(b))
            print(f"Lambda={lam:.3g} |b|={abs(b):.1f}: max|mu - b exp(-2i Im(Lz))|={e2:.1e}"
                  f"  ratios in [{lo:.4f},{hi:.4f}]  [1/L_b,L_b]=[{1 / Lb:.4f},{Lb:.4f}]")
    print()
    print("(3) Lemma 4.1: L' = L max(2/(1-3e), 4(1+e)/(1-r^2)), r = (1+e)/(2(1-e))")
    for b in [0.05, 0.1, 0.2, 0.3]:
        Lb = (1 + b) / (1 - b)
        out = []
        for name, e in [("Teichmueller model, e=|b|", b), ("plane wave, e=2|b|/(1-|b|)", 2 * b / (1 - b))]:
            if e < 1 / 3:
                r = (1 + e) / (2 * (1 - e))
                out.append(f"{name}: L'={Lb * max(2 / (1 - 3 * e), 4 * (1 + e) / (1 - r * r)):.3f}")
            else:
                out.append(f"{name}: e={e:.3f} >= 1/3, lemma not applicable")
        print(f"|b|={b}: " + ";  ".join(out))
    print()
    print("(4) Helmholtz polynomials cE_j(z) = z^j E_j(|z|^2) of (7.1), z* = 0")
    for lam in [2.0, -3.0, 0.01]:
        for j in [0, 1, 2, 5]:
            r = np.linspace(0.05, 1.5, 7)
            lhs = np.array([rr ** j * E(j, lam, rr * rr) for rr in r])
            if lam > 0:
                rhs = math.factorial(j) * (2 / math.sqrt(lam)) ** j * jv(j, math.sqrt(lam) * r)
            else:
                rhs = math.factorial(j) * (2 / math.sqrt(-lam)) ** j * iv(j, math.sqrt(-lam) * r)
            cEj = lambda z: z ** j * np.vectorize(lambda t: E(j, lam, t))(np.abs(z) ** 2)
            z = rng.uniform(-0.7, 0.7, 5) + 1j * rng.uniform(-0.7, 0.7, 5)
            lap5 = lambda hh: (cEj(z + hh) + cEj(z - hh) + cEj(z + 1j * hh) + cEj(z - 1j * hh) - 4 * cEj(z)) / hh ** 2
            lap = (4 * lap5(1e-3) - lap5(2e-3)) / 3
            print(f"lambda={lam:+.2f} j={j}: max|r^j E_j(r^2) - Bessel form| = {np.max(np.abs(lhs - rhs)):.1e}"
                  f"   max|Delta cE_j + lambda cE_j| (extrapolated 5-point stencil) = {np.max(np.abs(lap + lam * cEj(z))):.1e}")
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
