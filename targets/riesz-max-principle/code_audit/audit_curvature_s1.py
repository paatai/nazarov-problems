"""Independent numerical test of Theorem 4.7 (curvature boost) at s = 1, m = 2, d = 3.

Measure: mu = b*sigma (uniform on the unit sphere S^2) + nu_eps, where nu_eps is the push-forward to S^2 (graph over the
tangent plane at the south pole p = -e3) of eps^{-1} f_n(z/eps) dz, f_n(y') = |y'|^{-1} g_n(log|y'|),
g_n(v) = min(1, max(0, (2n-|v|)/n)).  In polar coordinates nu_eps = sum of horizontal rings on S^2 at horizontal radius
r = eps e^u, height -sqrt(1-r^2), with mass per du equal to 2 pi g_n(u) eps e^u.

s = 1 ring fields are elementary (kernel (y-x)/|y-x|^2):  ring radius r, height z0, mass M, at (rho, 0, z), h = z0 - z:
  P = (r-rho)^2+h^2, Q = (r+rho)^2+h^2, S = sqrt(PQ), X = r^2-rho^2+h^2
  F_z = M h / S
  F_rho = -2 M h^2 rho / (S (X+S))  if X >= 0,   = M (X/S - 1)/(2 rho)  if X < 0      (cancellation-free forms)
Uniform sphere (density b): on S^2 the field is -2 pi b q (normal); on the axis at distance R>1 from the centre it is
2 pi b g(R) towards the centre, g(R) = 1/R + (R^2-1)/(2R^2) log((R+1)/(R-1)).
Computes: off = e3-field at x_eps = p - eps e3;  sup_on = max over a fine grid of S^2 (meridian, by symmetry) of |field|.
Prediction (Thm 4.7 Steps 2,3): off -> beta + N_n, sup_on -> sqrt(beta^2 + a_n^2) as eps -> 0, beta = 2 pi b,
N_n = int 2 pi e^u/(e^{2u}+1) g_n(u) du, a_n = sup_r 2 pi r^{-1} int_0^r g_n(log t) dt.  Limit n -> inf: sqrt(1+pi^2/4).
Single-threaded (numpy/scipy).
"""
import sys
import numpy as np
from scipy.integrate import quad


def gn(u, n):
    return np.clip((2 * n - np.abs(u)) / n, 0.0, 1.0)


def ring_field(r, z0, M, rho, z):
    h = z0 - z
    P = (r - rho) ** 2 + h ** 2
    Q = (r + rho) ** 2 + h ** 2
    S = np.sqrt(P * Q)
    X = r * r - rho * rho + h * h
    Fz = M * h / S
    if rho == 0.0:
        Fr = 0.0
    elif X >= 0:
        Fr = -2 * M * h * h * rho / (S * (X + S))
    else:
        Fr = M * (X / S - 1) / (2 * rho)
    return Fr, Fz


def nu_field(rho, z, eps, n):
    """field of nu_eps at (rho,0,z): integrate ring fields over u in [-2n, 2n]."""
    def comp(u, k):
        r = eps * np.exp(u)
        z0 = -np.sqrt(1 - r * r)
        M = 2 * np.pi * gn(u, n) * eps * np.exp(u)
        return ring_field(r, z0, M, rho, z)[k]
    pts = [-n, n]
    if rho > 0:
        uq = np.log(rho / eps)
        if -2 * n < uq < 2 * n:
            pts.append(uq)
    pts = sorted(pts)
    out = []
    for k in (0, 1):
        val, err = quad(comp, -2 * n, 2 * n, args=(k,), points=pts, limit=400, epsabs=1e-11, epsrel=1e-11)
        out.append(val)
    return np.array(out)


def g_sphere(R):
    return 1 / R + (R * R - 1) / (2 * R * R) * np.log((R + 1) / (R - 1))


def run(n, eps, beta, ngrid=500):
    b = beta / (2 * np.pi)
    # off-support point just below the pole
    off = 2 * np.pi * b * g_sphere(1 + eps) + nu_field(0.0, -1 - eps, eps, n)[1]
    # support: meridian q = (sin gam, -cos gam); dense log grid near the pole + linear grid elsewhere
    gam_small = np.exp(np.linspace(np.log(eps * np.exp(-2 * n) / 5), np.log(0.3), ngrid))
    gam = np.concatenate([[0.0], gam_small, np.linspace(0.3, np.pi, 120)])
    best, gbest = 0.0, None
    for gm in gam:
        rho, z = np.sin(gm), -np.cos(gm)
        F = nu_field(rho, z, eps, n) if rho > 0 else np.array([0.0, nu_field(0.0, z, eps, n)[1]])
        F = F + (-beta) * np.array([rho, z])
        v = np.hypot(F[0], F[1])
        if v > best:
            best, gbest = v, gm
    return off, best, gbest


if __name__ == "__main__":
    beta = 4.0                                    # optimal beta = c^2/c' = (2pi)^2/pi^2, i.e. b = 2/pi
    print(f"target (n->inf, eps->0): sqrt(1+pi^2/4) = {np.sqrt(1 + np.pi ** 2 / 4):.6f};  planar pi/2 = {np.pi / 2:.6f}")
    for n in [int(a) for a in sys.argv[1:]] or [1, 2, 3]:
        Nn = quad(lambda u: 2 * np.pi * np.exp(u) / (np.exp(2 * u) + 1) * gn(u, n), -2 * n, 2 * n, points=[-n, n])[0]
        # a_n = sup_v 2 pi int_{-inf}^0 g_n(v+w) e^w dw  (Gauss law in the plane)
        vs = np.linspace(-2 * n, 2 * n + 2, 801)
        a_n = max(2 * np.pi * quad(lambda w: gn(v + w, n) * np.exp(w), -4 * n - 40, 0,
                                   points=[x for x in (-n - v, n - v, -2 * n - v, 2 * n - v) if -4 * n - 40 < x < 0],
                                   limit=200)[0] for v in vs)
        pred = (beta + Nn) / np.hypot(beta, a_n)
        print(f"n={n}: N_n={Nn:.6f} (c'=pi^2={np.pi ** 2:.6f}), a_n={a_n:.6f} (c=2pi={2 * np.pi:.6f}), "
              f"predicted eps->0 ratio={pred:.6f}", flush=True)
        for frac in [0.1, 0.03, 0.01]:
            eps = frac * np.exp(-2 * n)           # outer radius of the profile = frac
            off, sup_on, gb = run(n, eps, beta)
            print(f"   eps={eps:.3e} (outer radius {frac}): off={off:.6f} (pred {beta + Nn:.6f})  "
                  f"sup_supp={sup_on:.6f} (pred {np.hypot(beta, a_n):.6f}) at gamma={gb:.3e}  ratio={off / sup_on:.6f}",
                  flush=True)
