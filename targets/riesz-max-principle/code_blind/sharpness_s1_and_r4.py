"""Evidence only (single-threaded).

Part 1 (R1/R2 sharpness, m=2, s=1, exact 1-D formulas).
  f_eps(y) = |y|^{-1} g(eps log|y|), g(t) = (1-|t|)_+ on R^2. For s = 1 = m-1, Newton's theorem in the plane gives the in-plane field
  F(y) = -(mu(B_|y|)/|y|) yhat with mu(B_rho) = 2 pi int_0^rho g(eps log r) dr, and on the axis N(0,t) = -2 pi t int_0^inf g(eps log r)/(r^2+t^2) dr.
  Q(eps) = max_t |N(0,t)| / max_rho |F(rho)| should increase to pi/2 (never exceed it, by R1).

Part 2 (R4): f = (1-(theta/theta0)^2)_+^2 on the unit sphere (theta = polar angle), kernel K(z) = z/|z|^2.
  Checks: normal component on S equals -M/2; max_S |T| attained on supp f; sup over R^3 / sup over supp.
"""
import math

import numpy as np
from scipy import integrate, optimize


def part1():
    print("Part 1: m=2, s=1, log-truncated homogeneous profile")
    for eps in (1.0, 0.5, 0.25, 0.1, 0.05, 0.02):
        # in-plane: |F(rho)| = (2 pi/rho) int_0^rho g(eps log r) dr ; with r = rho e^{-x}: = 2 pi int_0^inf g(eps log rho - eps x) e^{-x} dx
        def Fabs(tau):  # tau = eps log rho
            return 2 * math.pi * integrate.quad(lambda x: max(1 - abs(tau - eps * x), 0.0) * math.exp(-x), 0, np.inf,
                                                limit=400)[0]
        resF = optimize.minimize_scalar(lambda tau: -Fabs(tau), bounds=(-1.0, 1.5), method="bounded")
        Fmax = -resF.fun

        def Nabs(logt):
            t = math.exp(logt)
            # int_0^inf g(eps log r) t/(r^2+t^2) dr, r = e^u
            f = lambda u: max(1 - abs(eps * u), 0.0) * t * math.exp(u) / (math.exp(2 * u) + t * t)
            return 2 * math.pi * integrate.quad(f, -1 / eps, 1 / eps, limit=800, points=[0.0, logt])[0]
        resN = optimize.minimize_scalar(lambda lt: -Nabs(lt), bounds=(-3 / eps, 3 / eps), method="bounded")
        Nmax = -resN.fun
        print(f"  eps={eps:5.2f}: max|F|={Fmax:.6f} (2pi={2*math.pi:.6f})  max_t|N(0,t)|={Nmax:.6f} (pi^2={math.pi**2:.6f})"
              f"  Q={Nmax / Fmax:.6f}  (pi/2={math.pi/2:.6f})")


TH0 = 0.5


def fsph(th):
    q = 1 - (th / TH0) ** 2
    return np.where(q > 0, q * q, 0.0)


def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


NPSI = 256
PSI = (np.arange(NPSI) + 0.5) * 2 * math.pi / NPSI


def field_sphere(x):
    """R^1 mu(x) for mu = f dsigma on the unit sphere; spherical coordinates (phi, psi) about xhat."""
    x = np.asarray(x, float)
    r = np.linalg.norm(x)
    xh = x / r if r > 0 else np.array([0, 0, 1.0])
    a = np.array([1.0, 0, 0]) if abs(xh[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - (a @ xh) * xh; e1 /= np.linalg.norm(e1); e2 = np.cross(xh, e1)
    d = abs(r - 1)
    edges = np.concatenate([[0.0], np.geomspace(max(d, 1e-6) * 1e-2, math.pi, 50)])
    phis, ws = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        p, w = gl(12, lo, hi); phis.append(p); ws.append(w)
    phi = np.concatenate(phis); w = np.concatenate(ws)
    Y = (np.cos(phi)[:, None, None] * xh[None, None, :]
         + np.sin(phi)[:, None, None] * (np.cos(PSI)[None, :, None] * e1[None, None, :]
                                        + np.sin(PSI)[None, :, None] * e2[None, None, :]))
    th = np.arccos(np.clip(Y[..., 2], -1, 1))
    fv = fsph(th)
    Z = Y - x[None, None, :]
    K = Z / (Z ** 2).sum(-1, keepdims=True)
    wt = (w * np.sin(phi))[:, None] * fv * (2 * math.pi / NPSI)
    return (wt[..., None] * K).sum(axis=(0, 1))


def part2():
    print("Part 2: R4 on the unit sphere, f = (1-(theta/0.5)^2)_+^2")
    M = 2 * math.pi * integrate.quad(lambda t: float(fsph(t)) * math.sin(t), 0, TH0)[0]
    best_supp, best_S_out = 0.0, 0.0
    for th in np.linspace(0.001, math.pi - 0.001, 181):
        x = np.array([math.sin(th), 0, math.cos(th)])
        R = field_sphere(x)
        nrm = R @ x
        if th < 0.6 and abs(th - 0.3) < 0.01:
            print(f"  normal component at theta={th:.3f}: {nrm:.6f}  (-M/2 = {-M/2:.6f})")
        if abs(th - 2.0) < 0.01:
            print(f"  normal component at theta={th:.3f}: {nrm:.6f}  (-M/2 = {-M/2:.6f})")
        if th < TH0:
            best_supp = max(best_supp, np.linalg.norm(R))
        else:
            best_S_out = max(best_S_out, np.linalg.norm(R))
    best_off = 0.0; arg = None
    for r in np.concatenate([np.linspace(0.0, 0.95, 20), np.linspace(1.01, 2.5, 30)]):
        for th in np.linspace(0, math.pi, 61):
            x = np.array([r * math.sin(th), 0, r * math.cos(th)])
            v = np.linalg.norm(field_sphere(x))
            if v > best_off:
                best_off, arg = v, (r, th)
    print(f"  M={M:.6f}; max_supp|R|={best_supp:.6f}; max_(S minus supp)|R|={best_S_out:.6f}; "
          f"max_offS|R|={best_off:.6f} at (r,theta)={np.round(arg, 3)}; ratio={best_off / best_supp:.4f} (bound 19.2)")


if __name__ == "__main__":
    part1()
    part2()
