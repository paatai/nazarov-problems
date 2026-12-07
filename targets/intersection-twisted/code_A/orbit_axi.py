"""Axisymmetric orbit experiment in R^3 (evidence only): ball + thin cylinder <-> ball + thin disc.

Bodies are origin-symmetric and invariant under rotations about e3; rho is stored on a Chebyshev-type grid of the
colatitude gamma in [0, pi/2] (dense near both ends).  For u at colatitude alpha the great circle u^perp is
theta(s) with cos(gamma(s)) = sin(alpha) cos(s), so
    rho_{IK}(alpha) = (1/2) int_0^{2 pi} rho(gamma(s))^2 ds = 2 int_0^{pi/2} rho(gamma(s))^2 ds.
Tracked: beta_j, excess volume fraction E_j = |K_j \\ r_j B| / |r_j B| with r_j = rho_j(pi/4) (the "ball part"),
the inertia-position ratio D_j >= d_BM(K_j, B_3), and the leading-order model prediction E_{j+1} ~ (32/(3 pi^2)) E_j^2.
Usage: python3 orbit_axi.py r E0 [E0 ...]
"""
import sys
import numpy as np

N, M = 6000, 6000
k = np.arange(N + 1)
G = (np.pi / 2) * (1 - np.cos(np.pi * k / N)) / 2           # gamma grid on [0, pi/2]
s = (np.pi / 2) * (1 - np.cos(np.pi * np.arange(M + 1) / M)) / 2
ws = np.zeros(M + 1)
ws[1:] += np.diff(s) / 2
ws[:-1] += np.diff(s) / 2
wg = np.zeros(N + 1)
wg[1:] += np.diff(G) / 2
wg[:-1] += np.diff(G) / 2
SING, COSG = np.sin(G), np.cos(G)
BETA_BALL = 3 * np.pi ** 2 / 4
CMODEL = 32 / (3 * np.pi ** 2)


def evalrho(logrho, gam):
    return np.exp(np.interp(gam, G, logrho))


def I(rho):
    logrho = np.log(rho)
    out = np.empty_like(rho)
    cs = np.cos(s)
    for i in range(0, N + 1, 500):
        al = G[i:i + 500]
        cg = np.clip(np.sin(al)[:, None] * cs[None, :], 0.0, 1.0)
        gam = np.arccos(cg)
        out[i:i + 500] = 2 * (evalrho(logrho, gam) ** 2 * ws[None, :]).sum(axis=1)
    return out


def vol(rho):
    return (4 * np.pi / 3) * (rho ** 3 * SING * wg).sum()


def diagnostics(rho):
    rb = np.exp(np.interp(np.pi / 4, G, np.log(rho)))
    excess = (4 * np.pi / 3) * ((np.maximum(rho, rb) ** 3 - rb ** 3) * SING * wg).sum() / (4 * np.pi / 3 * rb ** 3)
    a = (2 * np.pi / 5) * 2 * (rho ** 5 * (SING ** 2 / 2) * SING * wg).sum()
    b = (2 * np.pi / 5) * 2 * (rho ** 5 * COSG ** 2 * SING * wg).sum()
    gp = G
    gam = np.arctan2(np.sqrt(a) * np.sin(gp), np.sqrt(b) * np.cos(gp))
    r_norm = evalrho(np.log(rho), gam) / np.sqrt(a * np.sin(gp) ** 2 + b * np.cos(gp) ** 2)
    return excess, r_norm.max() / r_norm.min(), rho.max() / rb


def main():
    r = float(sys.argv[1])
    for E0 in [float(e) for e in sys.argv[2:]]:
        ell = E0 / (1.5 * r * r)
        rho = np.maximum(1.0, np.minimum(ell / np.maximum(COSG, 1e-300), r / np.maximum(SING, 1e-300)))
        print(f"\n# ball + cylinder: r={r}, ell={ell:.3f} (angular width r/ell={r/ell:.2e}), model E0={E0}")
        print(f"{'j':>3s} {'beta_j':>13s} {'deficit':>10s} {'E_j':>10s} {'model E_j':>10s} {'D_j':>10s} {'max rho/ball':>13s}")
        Em = None
        for j in range(16):
            E, D, mx = diagnostics(rho)
            Em = E if Em is None else CMODEL * Em ** 2
            rn = I(rho)
            beta = vol(rn) / vol(rho) ** 2
            print(f"{j:3d} {beta:13.9f} {BETA_BALL - beta:10.3e} {E:10.4f} {Em:10.4f} {D:10.3f} {mx:13.3f}")
            rho = rn / rn.mean()
            if not np.isfinite(rho).all() or mx > 1e8:
                break


if __name__ == "__main__":
    main()
