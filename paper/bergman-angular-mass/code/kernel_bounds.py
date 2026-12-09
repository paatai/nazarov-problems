"""Part (a): closed-form kernel bounds for C00 and C0, and the explicit range of sectors.

Phi_alpha(r) = int_D |2 k_alpha(z, w)| dA(z), |w| = r, where k_alpha is the kernel of the weighted Bergman projection P_alpha
                = 2(alpha+1) 2F1(1-alpha/2, 1-alpha/2; 2; r^2)          (Euler transformation, constructor_A Lemma 1.3)
g(alpha)       = lim_{r->1} Phi_alpha(r) = 2(alpha+1) Gamma(alpha) / Gamma(1+alpha/2)^2.
C00 <= g(alpha) for every alpha > 0 (Lemma 1.3); C0 <= max(g(alpha), Phi_alpha(s) + s^-2) for 0 < s < 1 (Lemma 1.5).
The script also checks the closed form of Phi_alpha against direct quadrature (sanity check only).
"""
import mpmath as mp
import numpy as np
from quad import disk_grid

mp.mp.dps = 30


def g(a):
    return 2 * (a + 1) * mp.gamma(a) / mp.gamma(1 + a / 2) ** 2


def Phi(a, r):
    return 2 * (a + 1) * mp.hyp2f1(1 - a / 2, 1 - a / 2, 2, r * r)


def main():
    dg = lambda a: 1 / (a + 1) + mp.digamma(a) - mp.digamma(1 + a / 2)
    a_star = mp.findroot(dg, 1.1)
    gs = g(a_star)
    print("alpha* =", mp.nstr(a_star, 15), " g(alpha*) =", mp.nstr(gs, 15))
    print("g(1) = 16/pi =", mp.nstr(g(1), 15), " g(2) =", mp.nstr(g(2), 15))
    # rigorous decimal upper bound used in the text: C00 <= 5.0543
    assert g(mp.mpf("1.14")) < mp.mpf("5.0543")
    print("g(1.14) =", mp.nstr(g(mp.mpf("1.14")), 15), "< 5.0543")

    # sanity: closed form vs quadrature, alpha = 1.14, several r
    z, w = disk_grid(400, 800)
    for a in [1.14, 2.0, 0.5]:
        for r in [0.0, 0.5, 0.9]:
            ker = 2 * (a + 1) * (1 - r * r) ** a / (np.pi * (1 - z * r) ** (2 + a))
            num = np.sum(np.abs(ker) * w)
            print(f"alpha={a} r={r}: quadrature {num:.8f}  closed form {float(Phi(a, r)):.8f}")

    # Lemma 1.5: bound for C0 (f(0) real, not necessarily 0)
    best = (None, None, mp.inf)
    for a in np.linspace(0.6, 2.0, 141):
        a = mp.mpf(a)
        ga = g(a)
        # minimise Phi_a(s) + s^-2 over s in (0,1) (convex-ish, scan then refine)
        ss = np.linspace(0.3, 0.999, 700)
        vals = [Phi(a, mp.mpf(s)) + 1 / mp.mpf(s) ** 2 for s in ss]
        i = int(np.argmin([float(v) for v in vals]))
        b = max(ga, vals[i])
        if b < best[2]:
            best = (a, ss[i], b)
    print("C0 bound: alpha =", mp.nstr(best[0], 6), " s =", best[1], " bound =", mp.nstr(best[2], 10))
    a0, s0 = mp.mpf("0.69"), mp.mpf("0.84")
    t1, t2 = g(a0), Phi(a0, s0) + 1 / s0 ** 2
    assert max(t1, t2) < mp.mpf("5.6114")
    print("rigorous decimal: g(0.69) =", mp.nstr(t1, 12), " Phi_0.69(0.84) + 0.84^-2 =", mp.nstr(t2, 12), " max < 5.6114")

    # explicit range of sectors from A1 with C = 5.0543
    C = mp.mpf("5.0543")
    eps_A = mp.acos(1 / (2 * C - 1))
    print("eps_A =", mp.nstr(mp.degrees(eps_A), 10), "deg; opening", mp.nstr(2 * mp.degrees(eps_A), 10), "deg")
    print("delta_lin(eps) table, C = 5.0543:")
    for deg in [84, 85, 86, 88, 90, 100, 120, 150, 179]:
        e = mp.radians(deg)
        c = mp.cos(e)
        if e >= mp.pi / 2:
            d = max(1 / (2 * C), abs(c) / (1 + abs(c)))
        else:
            d = (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
        print(f"  eps = {deg:4d} deg: delta >= {mp.nstr(d, 6)}")


if __name__ == "__main__":
    main()
