"""Simulation of the random plane wave (evidence only, not used in any proof).

F = z_0 J_0(rho) + sum_{n=1}^{N} sqrt(2) J_n(rho) (z_{n,c} cos n psi + z_{n,s} sin n psi), truncated at
N = ceil(1.3 L + 25) with L = R + 2, where J_n(rho) < 1e-14 for rho <= L; this is the Fourier-Bessel model of
section 1.1 of blind_reconstruction_A.md.

On the grid of mesh h = 1/8 over [-L, L]^2 we record, per sample:
  N(R)      : number of nodal domains (components of {F>0}, 8-connected, and of {F<=0}, 4-connected) whose pixels
              all lie in D(R).  For a regular u, compact nodal components contained in D(R) correspond bijectively to
              bounded nodal domains with closure in D(R) (Gamma -> inner adjacent domain, Lemma 2.2), so this
              approximates N(R).
  N(R)-N(R-1): boundary layer (W4).
  Zgrid     : sign changes of F along the lines x_1 = k and x_2 = k (|k| < R) inside D(R) (W3).
              Rice's formula gives E Zgrid ~ sqrt(2) R^2 (zero density 1/(pi sqrt 2) per unit length, grid length
              ~ 2 pi R^2).
Usage: python3 rpw_sim.py  (writes nothing but stdout)
"""
import sys
import time
import numpy as np
from scipy.special import jv
from scipy import ndimage

H = 1.0 / 8


def sample_field(R, rng):
    L = R + 2
    xs = -L + H * np.arange(int(round(2 * L / H)) + 1)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    rho = np.hypot(X, Y)
    z = np.exp(1j * np.arctan2(Y, X))
    N = int(np.ceil(1.3 * L + 25))
    F = rng.standard_normal() * jv(0, rho)
    zn = np.ones_like(z)
    for n in range(1, N + 1):
        zn *= z
        a, b = rng.standard_normal(2)
        F += np.sqrt(2) * jv(n, rho) * (a * zn.real + b * zn.imag)
    return xs, rho, F


def grid_zeros(xs, rho, F, R):
    L = -xs[0]
    cnt = 0
    for k in range(-int(np.ceil(R)) + 1, int(np.ceil(R))):
        if abs(k) >= R:
            continue
        i = int(round((k + L) / H))
        for line, r in ((F[i, :], rho[i, :]), (F[:, i], rho[:, i])):
            inside = (r[1:] < R) & (r[:-1] < R)
            cnt += int(np.sum((np.sign(line[1:]) != np.sign(line[:-1])) & inside))
    return cnt


def domain_counts(rho, F, radii):
    s8 = np.ones((3, 3), dtype=int)
    s4 = ndimage.generate_binary_structure(2, 1)
    out = {r: 0 for r in radii}
    for mask, st in ((F > 0, s8), (F <= 0, s4)):
        lab, n = ndimage.label(mask, structure=st)
        if n == 0:
            continue
        rmax = ndimage.maximum(rho, labels=lab, index=np.arange(1, n + 1))
        for r in radii:
            out[r] += int(np.sum(rmax < r))
    return out


def main():
    rng = np.random.default_rng(20261221)
    plan = [(10, 40), (20, 20), (40, 10), (80, 4)]
    print("h = %.4f" % H)
    print("%4s %5s | %8s %8s | %8s %8s | %10s %10s | %8s" %
          ("R", "nsamp", "N/R^2", "sd", "dN/R^1.5", "max", "Zgrid/R^2", "sd", "sec"))
    for R, ns in plan:
        Ns, dNs, Zs = [], [], []
        t0 = time.time()
        for _ in range(ns):
            xs, rho, F = sample_field(R, rng)
            c = domain_counts(rho, F, (R, R - 1))
            Ns.append(c[R])
            dNs.append(c[R] - c[R - 1])
            Zs.append(grid_zeros(xs, rho, F, R))
        Ns, dNs, Zs = map(np.array, (Ns, dNs, Zs))
        print("%4d %5d | %8.4f %8.4f | %8.3f %8.3f | %10.4f %10.4f | %8.1f" %
              (R, ns, Ns.mean() / R**2, Ns.std() / R**2, dNs.mean() / R**1.5, dNs.max() / R**1.5,
               Zs.mean() / R**2, Zs.std() / R**2, time.time() - t0))
        sys.stdout.flush()
    print("Rice prediction for Zgrid/R^2 (large R): sqrt(2) = %.4f" % np.sqrt(2))
    print("Faber-Krahn bound N/R^2 <= 1/j01^2 = 0.1729")


if __name__ == "__main__":
    main()
