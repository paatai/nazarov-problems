"""Homogeneous double-cone model in R^3: density |x|^{s-2} on the double cone of half-angle phi about the z-axis
(phi = pi/2: the plane, counted twice). Degree-0 homogeneous field; ratio = max over directions psi of |R(psi)| / |R on cone|.
Usage: cone_model.py s phi_deg [phi_deg ...]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import numpy as np
from scipy.integrate import quad
from ringfield import ring_field

A = 40.0


def field(s, phi, r, z, on=False):
    sp, cp = np.sin(phi), np.cos(phi)

    def comp(u, c):
        rho = np.exp(u)
        F = np.zeros(2)
        for sg in (1.0, -1.0):
            Fr, Fz = ring_field(rho * sp, sg * rho * cp, r, z, s)
            F += (float(Fr), float(Fz))
        return 2 * np.pi * sp * np.exp(s * u) * F[c]
    pts = [0.0] if on else []
    edges = [-A] + pts + [A]
    out = []
    for c in (0, 1):
        tot = 0.0
        for a, b in zip(edges[:-1], edges[1:]):
            tot += quad(comp, a, b, args=(c,), limit=600, epsabs=1e-10, epsrel=1e-9)[0]
        out.append(tot)
    return np.array(out)


if __name__ == "__main__":
    s = float(sys.argv[1])
    for deg in map(float, sys.argv[2:]):
        phi = np.radians(deg)
        Fon = field(s, phi, np.sin(phi), np.cos(phi), on=True)
        best, arg = 0.0, None
        for psi in np.radians(np.concatenate([np.linspace(0, 90, 46), deg + np.array([-3, -1.5, -0.5, 0.5, 1.5, 3])])):
            if abs(psi - phi) < 1e-9 or psi < 0 or psi > np.pi / 2 + 1e-12:
                continue
            F = field(s, phi, np.sin(psi), np.cos(psi))
            n = float(np.hypot(*F))
            if n > best:
                best, arg = n, np.degrees(psi)
        print(f"s={s} phi={deg:.1f}: |R| on cone = {np.hypot(*Fon):.5f} (radial {Fon[0]:.4f}, axial {Fon[1]:.4f}); "
              f"max off-cone |R| = {best:.5f} at psi = {arg:.1f} deg; ratio = {best / np.hypot(*Fon):.4f}", flush=True)
