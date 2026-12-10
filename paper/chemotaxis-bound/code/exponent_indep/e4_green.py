"""Hostile audit E, evidence only: Lemma E4 of constructor_E.md against exact angular-mode Green's functions.

For a start on the circle |z| = a with wrapped-normal angle (variance 2 alpha), the quantity of Lemma E4 with h -> point mass at rho is
    I(alpha, rho) = int_0^V sum_l e^{-l^2 alpha} e^{H(rho)} q^{(l)}_v(a, rho) dv,
where q^{(l)} is the radial kernel (density w.r.t. m = r e^H) killed at rate l^2/r^2. We compute the resolvent proxy
    Rlam(alpha, rho) = sum_l e^{-l^2 alpha} e^{H(rho)} g^{(l)}_lam(a, rho),  lam = 1/V,
(g = int_0^inf e^{-lam v} q^{(l)}_v dv), which satisfies I <= e * Rlam, and compare e*Rlam with the bound (3.2):
    B = 2.954 [ J + sqrt(pi) (16 b sqrt(V)/a^2 + (8b/a) arcsinh sqrt(V/(b^2 alpha))) + theta(alpha) eps(gamma,V) J ],  J = 8V/a^2 + 8 sqrt(V)/a.
Discretisation: vertex-centred finite volumes, Scharfetter-Gummel conductances 1/int dr/m with log m linear on each edge, lumped masses.
One thread. Usage: python3 e4_green.py
"""
import numpy as np
from scipy.linalg import solve_banded

R1 = 2 ** -0.5


def H(r, g):
    r = np.asarray(r, float)
    return np.where(r < R1, g / 8 * (1 - np.log(2)),
                    np.where(r < 1, g / 4 * (np.log(np.maximum(r, 1e-300)) + 1 - r ** 2), -g / 4 * np.log(np.maximum(r, 1e-300))))


def make_grid(g, a, rmax, hfine):
    hl = min(0.002, 0.03 / np.sqrt(g))
    pts = [np.linspace(1e-3, 0.55, 300), np.arange(0.55, 1.3, hl), np.arange(1.3, rmax, 0.01),
           np.arange(a - 0.02, a + 0.02, hfine)]
    r = np.unique(np.concatenate(pts + [[a]]))
    r = r[(r > 0) & (r <= rmax)]
    return r


def setup(g, r, a):
    lm = np.log(r) + H(r, g) - H(a, g)           # log m at vertices, normalised by e^{H(a)}
    h = np.diff(r)
    dl = np.diff(lm)
    # int_{r_i}^{r_{i+1}} e^{-log m} dr with log m linear: h * (e^{-l_i} - e^{-l_{i+1}})/(l_{i+1}-l_i)
    with np.errstate(divide="ignore", invalid="ignore"):
        fac = np.where(np.abs(dl) > 1e-10, (1 - np.exp(-dl)) / dl, 1 - dl / 2)
    cond = 1.0 / (h * np.exp(-lm[:-1]) * fac)    # conductances
    half = np.zeros(len(r))
    half[:-1] += h / 2
    half[1:] += h / 2
    M = np.exp(lm) * half                         # lumped speed-measure masses
    return cond, M


def green_column(r, cond, M, lam, l, j):
    """Solve (lam + l^2/r^2) M g - div(cond grad g) = e_j; returns g (density w.r.t. m) at all vertices."""
    N = len(r)
    diag = (lam + l * l / r ** 2) * M
    diag[:-1] += cond
    diag[1:] += cond
    ab = np.zeros((3, N))
    ab[0, 1:] = -cond
    ab[1] = diag
    ab[2, :-1] = -cond
    rhs = np.zeros(N)
    rhs[j] = 1.0
    return solve_banded((1, 1), ab, rhs)


def eps_E2(g, V):
    b0 = g / 2 - 4
    return (b0 ** 2 * V / 16 + b0 ** 1.5 * np.sqrt(3 * V) / 8) / (np.exp(3 * b0 / 16) - 1) + np.exp(-3 * b0 / 16)


def bound_32(g, a, alpha, V):
    b = 2 * max(a, 1.0)
    J = 8 * V / a ** 2 + 8 * np.sqrt(V) / a
    th = 1 + np.sqrt(np.pi / alpha)
    return 2.954 * (J + np.sqrt(np.pi) * (16 * b * np.sqrt(V) / a ** 2 + 8 * b / a * np.arcsinh(np.sqrt(V / (b * b * alpha))))
                    + th * eps_E2(g, V) * J)


def run(g, a, rhos, V=1.5, alphas=(1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6), hfine=2e-5):
    r = make_grid(g, a, a + (12 if g <= 100 else 2), hfine)
    cond, M = setup(g, r, a)
    j = int(np.argmin(np.abs(r - a)))
    a_eff = r[j]
    idx = [int(np.argmin(np.abs(r - rho))) for rho in rhos]
    lam = 1.0 / V
    amin = min(alphas)
    lmax = int(np.sqrt(40 / amin)) + 1
    G = np.zeros((lmax + 1, len(idx)))
    for l in range(lmax + 1):
        gcol = green_column(r, cond, M, lam, l, j)
        G[l] = np.exp(H(r[idx], g) - H(a, g)) * gcol[idx]
    ls = np.arange(lmax + 1)
    w = np.where(ls == 0, 1.0, 2.0)
    print(f"# gamma={g:g} a={a_eff:.6f} (b={2 * max(a_eff, 1):.3f}) V={V} N={len(r)} lmax={lmax} hfine={hfine:g}")
    print("#   alpha     rho      e*Rlam   bound(3.2)   ratio   slope dR/dlog10(1/alpha) [free-space 1.151]")
    for k, ri in enumerate(idx):
        prev = None
        for al in alphas:
            Rl = float(np.sum(w * np.exp(-ls ** 2 * al) * G[:, k]))
            B = bound_32(g, a_eff, al, V)
            sl = "" if prev is None else f"{Rl - prev:8.3f}"
            print(f"{al:9.1e} {r[ri]:9.6f} {np.e * Rl:10.3f} {B:11.2f} {np.e * Rl / B:8.4f}   {sl}")
            prev = Rl
    return


if __name__ == "__main__":
    for g in (100.0, 1600.0):
        a1 = R1 + g ** -0.5
        run(g, a1, [a1, a1 - 1e-4, R1, 0.5, R1 / 2])
        run(g, 1.5, [1.5, 1.5 - 1 / g, 1.5 - 2 / g])
        run(g, 3.0, [3.0, 3.0 - 2 / g])
