"""Ratios sup|R^s mu| / sup_{supp mu}|R^s mu| and density ratios theta_mu / Lambda for axisymmetric densities on S^2,
and the planar (ENV) maximum principle for the projected measures nu (compact and non-compact support).  Evidence only.

Axisymmetric densities f(y) = F(y_3); fields are evaluated in the meridian half-plane {x_2 = 0, x_1 >= 0}.
Run:  nice -n 10 python3 check_ratios.py  > ratios_out.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from sphere_fields import field_mu, field_nu, frame


def cap(centre_z, psi0, k=3):
    """(1 - (psi/psi0)^2)_+^k, psi = angle to the pole (0,0,centre_z), centre_z = +-1."""
    def f(y):
        psi = np.arccos(np.clip(centre_z * y[:, 2], -1.0, 1.0))
        return np.clip(1.0 - (psi / psi0) ** 2, 0.0, None) ** k
    return f


def band(h, k=3):
    return lambda y: np.clip(1.0 - (y[:, 2] / h) ** 2, 0.0, None) ** k


def full(y):
    return 1.0 + y[:, 2]


def meridian(theta):
    return np.stack([np.sin(theta), np.zeros_like(theta), np.cos(theta)], axis=1)


def scan(name, f, s, supp_theta, nth=241, kw=None):
    kw = kw or dict(nu=180, nphi=160)
    th = np.linspace(1e-4, np.pi - 1e-4, nth)
    pts = meridian(th)
    fv = f(pts)
    on = np.array([np.linalg.norm(field_mu(p, f, s, **kw)) for p in pts])
    insupp = supp_theta(th)
    Lam = on[insupp].max()
    supS = on.max()
    best = (supS, 1.0, 0.0)
    for r in np.concatenate([np.linspace(0.3, 0.97, 18), 1 - np.geomspace(0.02, 1e-3, 6),
                             1 + np.geomspace(1e-3, 0.02, 6), np.linspace(1.03, 2.5, 18)]):
        vals = np.array([np.linalg.norm(field_mu(r * p, f, s, **kw)) for p in pts[::4]])
        i = vals.argmax()
        if vals[i] > best[0]:
            best = (vals[i], r, th[::4][i])
    # density ratio: caps about meridian points, chordal radius rr
    th_r = []
    for rr in np.geomspace(0.01, 2.0, 25):
        ang = 2 * np.arcsin(min(rr / 2, 1.0))
        u, wu = np.polynomial.legendre.leggauss(60)
        tt = 0.5 * ang * (u + 1); wt = 0.5 * ang * wu
        phi = 2 * np.pi * np.arange(96) / 96
        mx = 0.0
        for p in pts[::6]:
            e1, e2 = frame(p)
            y = (np.cos(tt)[:, None, None] * p + np.sin(tt)[:, None, None] *
                 (np.cos(phi)[None, :, None] * e1 + np.sin(phi)[None, :, None] * e2))
            m = np.sum((wt * np.sin(tt))[:, None] * (2 * np.pi / 96) * f(y.reshape(-1, 3)).reshape(len(tt), -1))
            mx = max(mx, m / rr ** s)
        th_r.append(mx)
    theta_est = max(th_r)
    print(f"{name:34s} s={s:4.2f}  Lambda={Lam:.4e}  sup_S/Lambda={supS/Lam:.4f}  "
          f"sup_R3/Lambda={best[0]/Lam:.4f} (at r={best[1]:.4f}, theta={best[2]:.3f})  theta_mu/Lambda>={theta_est/Lam:.4f}",
          flush=True)
    return Lam


def planar_env(name, f, s, supp_rho):
    """|R^s_2 nu| along the ray xi = (rho, 0): nu is radial, so this is the whole picture."""
    rhos = np.concatenate([np.linspace(0.0, 3.0, 121)[1:], np.geomspace(3.0, 60.0, 60)])
    vals = np.array([np.linalg.norm(field_nu(np.array([r, 0.0]), f, s, nu=200, nphi=160)) for r in rhos])
    ins = supp_rho(rhos)
    print(f"  planar ENV {name:24s} s={s:4.2f}: max on supp nu = {vals[ins].max():.5e}, "
          f"max off supp nu = {vals[~ins].max() if (~ins).any() else float('nan'):.5e}", flush=True)


if __name__ == "__main__":
    psi0 = 1.0
    rho_S = np.tan((np.pi - psi0) / 2)          # south cap -> disc |xi| <= rho_S
    rho_N = np.tan(psi0 / 2) ** -1              # north cap -> |xi| >= cot(psi0/2)
    for s in (1.25, 1.5, 1.75):
        planar_env("south cap (disc)", cap(-1, psi0), s, lambda r: r <= rho_S)
        planar_env("north cap (|xi|>=r0)", cap(+1, psi0), s, lambda r: r >= rho_N)
    for s in (1.25, 1.5, 1.75):
        scan("south cap psi0=1.0", cap(-1, 1.0), s, lambda t: t >= np.pi - 1.0)
        scan("north cap psi0=0.3", cap(+1, 0.3), s, lambda t: t <= 0.3)
        scan("band |y3|<0.3", band(0.3), s, lambda t: np.abs(np.cos(t)) <= 0.3)
        scan("full support 1+y3", full, s, lambda t: t >= 0)
