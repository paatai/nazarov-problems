"""Light numerical checks for constructor_F.md (evidence only, not proof).

(1) Lemma F3: f(1) = int_{r1}^1 m(y)^{-1} int_y^oo m(z) dz dy  (= E_1 tau_{r1}) versus (0.8285 log g + 1.67)/g and 2 log g / g.
(2) Lemma F2(a): min over |x - mu| <= sqrt(mu) of x g_mu(x) / sqrt(mu) versus 0.1467.
(3) Lemma F5: C_5 = sup_{g >= 100} eps_5(g) on a grid.
(4) Theorem F1: the smallest grid value of gamma from which (G2)-(G4) hold.
(5) Lemma F4: the radial kernel at the rim, sqrt(v) * D_v(r1, rho), rho in [r1 - sqrt(v)/10, r1],
    via the backward-Euler scheme of code_blind_D/radial_modes.py (used read-only).
Usage: python3 check_F.py [part ...]   (default: all parts)
"""
import sys
import os
import numpy as np
from scipy import integrate, special

R1 = 2 ** -0.5


def Hval(r, g):
    if r < R1:
        return g / 8 * (1 - np.log(2))
    if r < 1:
        return g / 4 * (np.log(r) + 1 - r * r)
    return -g / 4 * np.log(r)


def part1():
    print("# (1) Lemma F3: f(1) = E_1 tau_{r1}")
    print("#   gamma        f(1)*g     (0.8285 log g + 1.67)    2 log g     f(1)*g/log g")
    for g in [1e2, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8]:
        def inner(y):
            hy = Hval(y, g)
            f = lambda z: (z / y) * np.exp(Hval(z, g) - hy)
            sc = 1 / np.sqrt(g)
            pts = [y, min(1.0, y + 10 * sc), 1.0]
            pts = sorted(set(pts))
            val = 0.0
            for a, b in zip(pts[:-1], pts[1:]):
                if b > a:
                    val += integrate.quad(f, a, b, limit=200, epsabs=0, epsrel=1e-10)[0]
            val += integrate.quad(f, 1.0, np.inf, limit=200, epsabs=0, epsrel=1e-10)[0]
            return val
        sc = 1 / np.sqrt(g)
        bps = [R1, R1 + sc, R1 + 10 * sc, R1 + 100 * sc, 1.0]
        bps = [b for b in bps if b <= 1.0]
        bps = sorted(set(bps + [1.0]))
        tot = 0.0
        for a, b in zip(bps[:-1], bps[1:]):
            tot += integrate.quad(inner, a, b, limit=200, epsabs=0, epsrel=1e-8)[0]
        L = np.log(g)
        print(f"{g:9.0e} {tot * g:12.4f} {0.8285 * L + 1.67:16.4f} {2 * L:14.4f} {tot * g / L:14.4f}")


def part2():
    print("# (2) Lemma F2(a): min_{|x-mu|<=sqrt(mu)} x g_mu(x)/sqrt(mu)  (claimed >= 0.1467)")
    for mu in [250, 1e3, 1e4, 1e6, 1e8]:
        xs = mu + np.sqrt(mu) * np.linspace(-1, 1, 2001)
        logv = mu * np.log(xs) - xs - special.gammaln(mu)
        print(f"  mu={mu:9.0e}  min={np.exp(logv.min()) / np.sqrt(mu):.5f}")


def part3():
    print("# (3) Lemma F5: eps_5(gamma) = Mbar*[0.2929 v*/(e^{g/4-1-v*}-1) + 0.5 exp(-(0.0609 v* - 0.2929)^2/0.2436)]")
    k = (1 + R1) / 2
    best = (0, 0)
    for g in np.exp(np.linspace(np.log(100), np.log(1e5), 20001)):
        vs = k * g * g ** -0.5 - np.sqrt(2)
        Mb = 0.0915 * g * g
        e = Mb * (0.2929 * vs / np.expm1(g / 4 - 1 - vs) + 0.5 * np.exp(-(0.0609 * vs - 0.2929) ** 2 / 0.2436))
        if e > best[0]:
            best = (e, g)
    print(f"  sup over [100, 1e5] (grid): eps_5 = {best[0]:.1f} at gamma = {best[1]:.1f}; eps_5 decreases to 0 beyond")
    for g in [100, 300, 1e3, 3e3, 1e4, 1e5]:
        vs = k * g ** 0.5 - np.sqrt(2)
        Mb = 0.0915 * g * g
        e = Mb * (0.2929 * vs / np.expm1(g / 4 - 1 - vs) + 0.5 * np.exp(-(0.0609 * vs - 0.2929) ** 2 / 0.2436))
        print(f"  gamma={g:8.0f}  eps_5={e:.3e}")


def part4():
    print("# (4) Theorem F1: conditions (G2)-(G4) on a log grid (C1 = 3e4)")
    C1 = 3e4
    first = {}
    for lg in np.arange(2, 80, 0.25):
        g = 10.0 ** lg
        L = np.log(g)
        G2 = np.log2(g ** 0.5 / (C1 * L)) >= 1 + 0.25 * np.log2(g)
        G3 = (np.exp(-special.gammaln(g / 8 + 1)) + 2.5 * np.exp(-(g / 256) * np.log(g / 2))) <= 0.01 * C1 / g
        G4 = 2 * np.exp(-np.sqrt(g) / 128) <= 0.0034 * g ** -0.25
        for name, ok in (("G2", G2), ("G3", G3), ("G4", G4)):
            if ok and name not in first:
                first[name] = lg
    print("  first log10(gamma) on the grid where each holds:", first)


def part5():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_blind_D"))
    from radial_modes import Radial
    print("# (5) Lemma F4: sqrt(v) * D_v(r1, rho) for rho in [r1 - sqrt(v)/10, r1] (claimed >= 0.1; diag >= 0.112)")
    for g in [1e4, 1e5]:
        rad = Radial(g, 6.0)
        j = int(np.searchsorted(rad.e, R1)) - 1
        vs = [v for v in [8 / g, 2e-4, 5e-4, 1e-3] if 8 / g <= v <= 1e-3]
        for v in vs:
            U0 = np.zeros((rad.N, 1))
            U0[j, 0] = 1.0
            U = rad.evolve(U0, 0, v, 400)
            D = rad.dens(U)[:, 0]
            sel = (rad.r >= R1 - np.sqrt(v) / 10) & (rad.r <= R1 + 1e-12)
            # point start at r1: the cell containing r1 is the start cell
            print(f"  gamma={g:7.0e} v={v:8.2e} N={rad.N}  sqrt(v)*D_v(r1,r1)={np.sqrt(v) * D[j]:.4f}"
                  f"  min over rho-window={np.sqrt(v) * D[sel].min():.4f}  (cells in window: {sel.sum()})")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["1", "2", "3", "4", "5"]
    for p in parts:
        {"1": part1, "2": part2, "3": part3, "4": part4, "5": part5}[p]()
        sys.stdout.flush()
