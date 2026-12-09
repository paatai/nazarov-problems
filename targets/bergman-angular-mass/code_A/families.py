"""Explicit families for part (b): ratio R(f, eps) = min over rotations beta of mu_{e^{i beta} f}(Sigma_eps) / ||f||_1.

Functions singular at z = 1 are integrated in polar coordinates centred at 1 (z = 1 - om, om = rho e^{i th}, |th| < pi/2,
0 < rho < rmax(th)) with a power-graded radial variable rho = rmax u^p; om is passed to the integrand exactly (computing
1 - z in floating point loses rho below 1e-16). Functions with f(-z) = +-f(z) and singularities at +-1 use the right
half-disk (rmax = min(2 cos th, 1/cos th)) and symmetry. Others use the standard polar disk grid.
The minimum over rotations comes from a 0.1-degree histogram of arg f weighted by |f| dA (sliding circular window).
'bal' = |int f dA| / ||f||_1 must be ~0 (f(0) = 0); it checks the quadrature.
"""
import numpy as np
from quad import disk_grid

NB = 3600
PMAX = 25.0


def _gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def grid_at1(p=8.0, half=False, nth=600, nrho=600):
    p = min(p, PMAX)
    if half:
        parts = [_gl(nth // 4, -np.pi / 2, -np.pi / 4), _gl(nth // 2, -np.pi / 4, np.pi / 4),
                 _gl(nth // 4, np.pi / 4, np.pi / 2)]
        th = np.concatenate([q[0] for q in parts]); wth = np.concatenate([q[1] for q in parts])
    else:
        th, wth = _gl(nth, -np.pi / 2, np.pi / 2)
    u, wu = _gl(nrho, 0.0, 1.0)
    TH, U = np.meshgrid(th, u, indexing="ij")
    WTH, WU = np.meshgrid(wth, wu, indexing="ij")
    c = np.cos(TH)
    rmax = np.minimum(2 * c, 1 / c) if half else 2 * c
    rho = rmax * U ** p
    drho = rmax * p * U ** (p - 1)
    om = (rho * np.exp(1j * TH)).ravel()
    return 1 - om, om, (WTH * WU * drho * rho).ravel()


def ratio(vals, w, eps_list):
    a = np.abs(vals) * w
    tot = a.sum()
    bal = abs((vals * w).sum()) / tot
    ang = np.angle(vals)
    h, _ = np.histogram(ang, bins=NB, range=(-np.pi, np.pi), weights=a)
    cs = np.concatenate([[0], np.cumsum(np.concatenate([h, h]))])
    out = {}
    for e in eps_list:
        k = int(round(e / np.pi * NB))
        out[e] = ((cs[k:k + NB] - cs[:NB]).min() / tot, (np.abs(ang) < e) @ a / tot)
    return out, bal


def main():
    eps_list = [np.radians(d) for d in (30, 45, 60, 90)]
    best = {e: (1.0, "") for e in eps_list}
    rows = []

    def rep(name, vals, w):
        out, bal = ratio(vals, w, eps_list)
        s = "  ".join(f"{np.degrees(e):.0f}:{out[e][0]:.4f}" for e in eps_list)
        print(f"{name:44s} bal={bal:.1e}  {s}", flush=True)
        if bal < 1e-3:
            for e in eps_list:
                if out[e][0] < best[e][0]:
                    best[e] = (out[e][0], name)

    print("min-over-rotations ratio at eps = 30, 45, 60, 90 deg; z^N gives eps/pi =",
          ", ".join(f"{d / 180:.4f}" for d in (30, 45, 60, 90)))
    print("== F1 spirals")
    for g in (0.5, 1.0, 1.5, 1.8, 1.95):
        z, om, w = grid_at1(p=max(8.0, 4.0 / (2 - g)))
        lom = np.log(om)
        for lam in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0):
            v = np.exp(-(g + 1j * lam) * lom)
            rep(f"(1-z)^-({g}+{lam}i) - 1", v - 1, w)
            rep(f"z (1-z)^-({g}+{lam}i)", z * v, w)
    print("== F1' spirallike Koebe z (1-z)^(-2 e^{i psi} cos psi) and powers")
    for psi_deg in (15, 30, 45, 60, 75):
        psi = np.radians(psi_deg)
        s = 2 * np.exp(1j * psi) * np.cos(psi)
        for m in (1, 2, 3):
            if m * s.real >= 2:
                continue
            z, om, w = grid_at1(p=max(8.0, 4.0 / (2 - m * s.real)))
            rep(f"spirallike Koebe psi={psi_deg} power {m}", (z * np.exp(-s * np.log(om))) ** m, w)
    print("== F2 lacunary sum_{k=1}^K 2^{ks} e^{i th_k} z^{2^k}")
    rng = np.random.default_rng(1)
    z, w = disk_grid(500, 4096)
    for K in (3, 5, 7):
        for s in (0.5, 1.0):
            for ph in ("zero", "rand"):
                th = np.zeros(K) if ph == "zero" else rng.uniform(0, 2 * np.pi, K)
                v = sum(2 ** (k * s) * np.exp(1j * th[k - 1]) * z ** (2 ** k) for k in range(1, K + 1))
                rep(f"lacunary K={K} s={s} phases={ph}", v, w)
    print("== F3 powers of univalent maps (each base map univalent; f in L^1_a iff m g < 2)")
    for m in (2, 3, 4, 6):
        for gfrac in (0.5, 0.8, 0.95):
            g = gfrac * 2 / m
            z, om, w = grid_at1(p=max(8.0, 4.0 / (2 - m * g)))
            lW = np.log(2 - om) - np.log(om)
            rep(f"(((1+z)/(1-z))^{g:.3f} - 1)^{m}", (np.exp(g * lW) - 1) ** m, w)
            rep(f"(z (1-z)^-{g:.3f})^{m}", (z * np.exp(-g * np.log(om))) ** m, w)
    z, om, w = grid_at1(p=8.0, half=True)
    L = 0.5 * (np.log(2 - om) - np.log(om))
    for m in (1, 2, 3, 5, 8):
        v = L ** m
        rep(f"strip map (1/2 log((1+z)/(1-z)))^{m}", np.concatenate([v, (-1) ** m * v]), np.concatenate([w, w]))
    print("== F4 boundary-concentrated maps whose large values avoid Sigma_eps")
    for g in (1.0, 1.4, 1.6, 1.8, 1.9):
        z, om, w = grid_at1(p=max(8.0, 4.0 / (2 - g)))
        Wg = np.exp(g * (np.log(2 - om) - np.log(om)))
        rep(f"1 - ((1+z)/(1-z))^{g}", 1 - Wg, w)
        rep(f"1 - ((1+z)/(1-z))^{g} + 0.5 z", 1 - Wg + 0.5 * z, w)
        for N in (2, 8):
            rep(f"z^{N} (1 - ((1+z)/(1-z))^{g})", z ** N * (1 - Wg), w)
    print("== F5 random polynomials, degree 64, coefficients N(0,1) * sqrt(k+1)")
    z, w = disk_grid(300, 2048)
    for trial in range(3):
        c = (rng.standard_normal(64) + 1j * rng.standard_normal(64)) * np.sqrt(np.arange(1, 65) + 1)
        rep(f"random polynomial #{trial}", np.polyval(np.concatenate([c[::-1], [0]]), z), w)
    print("== smallest ratio per eps among rows with bal < 1e-3")
    for e in eps_list:
        print(f"  eps={np.degrees(e):.0f}: {best[e][0]:.4f}  ({best[e][1]})")


if __name__ == "__main__":
    main()
