"""Hostile audit: independent checks of Theorem 4 (residue formula), Cor 4.2, Prop 4.3.

(1) mpmath (60 digits) evaluation of (4.1) for G_N=(w^N-1)/(w-1) at z0=1 and z0=0, vs 1-H_N and 1/N-1/(N-1).
(2) Direct p.v. quadrature, polar coordinates centred at z0, with subtraction of the angular limit of nu at z0,
    over truncation discs D(c,R) NOT centred at z0 (tests independence of the truncation disc).
(3) Prop 4.3(a) for random a, N, M (z0=0 is a zero of order N of G when N>=1).
(4) Cor 4.2: B nu(z0) = d/dz Psi(z0), Psi=(conj P - L)/G, by central differences in mpmath.
Evidence only.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 60


def polyfromroots(roots):
    poly = [mp.mpc(1)]  # low -> high
    for z in roots:
        new = [mp.mpc(0)] * (len(poly) + 1)
        for j, cj in enumerate(poly):
            new[j + 1] += cj
            new[j] -= z * cj
        poly = new
    return poly


def residue_formula(coeffs_G, zeros_with_mult, z0):
    """(4.1): sum_a conj(P(a)-P(z0)) Res_a 1/(G (w-z0)^2); coefficients low->high, zeros {a: k_a}."""
    cP = [mp.mpc(0)] + [coeffs_G[j] / (j + 1) for j in range(len(coeffs_G))]
    P = lambda w: mp.polyval(cP[::-1], w)
    Gf = lambda w: mp.polyval(coeffs_G[::-1], w)
    tot = mp.mpc(0)
    for a, k in zeros_with_mult.items():
        if abs(a - z0) < mp.mpf(10) ** (-40):
            continue
        # Res_a of 1/(G (w-z0)^2) by the Cauchy integral on a small circle (exact up to the trapezoid error,
        # which is negligible: the integrand is analytic in an annulus around the circle)
        rr = mp.mpf("0.01")
        Mq = 96
        s = mp.mpc(0)
        for j in range(Mq):
            t = 2 * mp.pi * j / Mq
            w = a + rr * mp.expj(t)
            s += rr * mp.expj(t) / (Gf(w) * (w - z0) ** 2)
        res = s / Mq
        tot += mp.conj(P(a) - P(z0)) * res
    return tot


def ring(N):
    om = [mp.expj(2 * mp.pi * k / N) for k in range(1, N)]
    coeffs = [mp.mpc(1)] * N  # sum_{j<N} w^j
    return coeffs, {a: 1 for a in om}


def nu_np(zeros, w):
    G = np.prod(w[..., None] - zeros, axis=-1)
    return np.conj(G) / G


def pv_quadrature(zeros, z0, c, R, nth=8192, npan=400, ng=10, mult0=0):
    """B_{D(c,R)} nu(z0), nu=conj(G)/G, G=(w-z0)^mult0 prod(w-zeros); polar quadrature about z0 with
    subtraction of the angular limit nu0(theta) of nu at z0 (p.v. with circular truncation)."""
    zeros = np.asarray(zeros, dtype=complex)
    th = (np.arange(nth) + 0.5) * 2 * np.pi / nth
    e = np.exp(1j * th)
    d = z0 - c
    pr = (np.conj(d) * e).real
    rho = -pr + np.sqrt(pr ** 2 + R ** 2 - abs(d) ** 2)
    gamma = np.prod(z0 - zeros)
    nu0 = (np.conj(gamma) / gamma) * np.exp(-2j * mult0 * th)
    xg, wg = np.polynomial.legendre.leggauss(ng)
    tot = np.zeros(nth, dtype=complex)
    for i in range(npan):
        a_ = (i / npan) ** 2
        b_ = ((i + 1) / npan) ** 2
        for x, wq in zip(xg, wg):
            s = a_ + (b_ - a_) * (x + 1) / 2
            w = z0 + s * rho * e
            val = nu_np(zeros, w) * np.exp(-2j * mult0 * th)
            tot += wq * (b_ - a_) / 2 * (val - nu0) / s
    inner = tot + nu0 * np.log(rho)
    return -2.0 * np.mean(e ** (-2) * inner)   # -(1/pi) * int_0^{2pi} ... dtheta


if __name__ == "__main__":
    out = []
    out.append("(1) ring with a gap, residue formula (4.1) at 60 digits")
    for N in [2, 3, 4, 5, 8, 9, 16, 24, 32, 48, 64]:
        coeffs, zs = ring(N)
        b1 = residue_formula(coeffs, zs, mp.mpc(1))
        b0 = residue_formula(coeffs, zs, mp.mpc(0))
        HN = mp.harmonic(N)
        out.append(f"N={N:3d}  B(1)={mp.nstr(b1.real, 15)}{mp.nstr(b1.imag, 3):>10}i  1-H_N={mp.nstr(1 - HN, 15)}"
                   f"  |diff|={mp.nstr(abs(b1 - (1 - HN)), 3)}   B(0)={mp.nstr(b0.real, 12)}"
                   f"  1/N-1/(N-1)={mp.nstr(mp.mpf(1)/N - mp.mpf(1)/(N-1), 12)}  |diff|={mp.nstr(abs(b0-(mp.mpf(1)/N-mp.mpf(1)/(N-1))), 3)}")
    out.append("")
    out.append("(2) direct p.v. quadrature over non-concentric discs D(c,R) (double precision)")
    for N in [3, 5, 9]:
        zs = np.array([np.exp(2j * np.pi * k / N) for k in range(1, N)])
        H = sum(1.0 / j for j in range(1, N + 1))
        for (c, R) in [(0.0, 4.0), (0.3 + 0.2j, 2.5), (-0.5 + 0.1j, 1.8)]:
            q1 = pv_quadrature(zs, 1.0 + 0j, c, R)
            q0 = pv_quadrature(zs, 0.0 + 0j, c, R)
            out.append(f"N={N} D(c={c},R={R}): B(1)~{q1.real:+.6f}{q1.imag:+.6f}i (1-H_N={1-H:+.6f});"
                       f"  B(0)~{q0.real:+.6f}{q0.imag:+.6f}i (1/N-1/(N-1)={1/N-1/(N-1):+.6f})")
    # a disc NOT containing all zeros: the value must change (sanity check that the test is sensitive)
    zs = np.array([np.exp(2j * np.pi * k / 5) for k in range(1, 5)])
    q1 = pv_quadrature(zs, 1.0 + 0j, 1.0 + 0j, 0.9)
    out.append(f"sensitivity: N=5, D(1,0.9) (does not contain all zeros): B(1)~{q1:.6f} (differs from 1-H_5={1-sum(1/j for j in range(1,6)):.6f})")
    out.append("")
    out.append("(3) Prop 4.3(a): G = w^N (w-a)^M, z0=0; residue formula and quadrature vs closed form")
    rng = np.random.default_rng(7)
    for (Nn, M) in [(0, 1), (0, 3), (1, 1), (2, 3), (3, 2)]:
        a = complex(rng.normal(), rng.normal())
        a = a / abs(a) * 0.7
        closed = -(np.conj(a) / a) ** (Nn + M + 1) * M / ((Nn + 1) * (Nn + M + 1))
        q = pv_quadrature(np.array([a] * M), 0.0 + 0j, 0.1 - 0.05j, 1.6, mult0=Nn)
        am = mp.mpc(a.real, a.imag)
        poly = polyfromroots([mp.mpc(0)] * Nn + [am] * M)
        zw = {am: M} if Nn == 0 else {mp.mpc(0): Nn, am: M}
        res = residue_formula(poly, zw, mp.mpc(0))
        out.append(f"N={Nn} M={M} a={a:.4f}: closed={closed:.6f}  residue={complex(res):.6f}  quadrature={q:.6f}")
    out.append("")
    out.append("(4) Cor 4.2: B nu(z0) vs d/dz Psi(z0) (Psi=(conj P-L)/G, L Lagrange interp. of conj P(a)), random simple zeros")
    for trial in range(3):
        n = 5 + 2 * trial
        zr = [mp.mpc(rng.normal(), rng.normal()) for _ in range(n)]
        poly = polyfromroots(zr)
        cP = [mp.mpc(0)] + [poly[j] / (j + 1) for j in range(len(poly))]
        P = lambda w, cP=cP: mp.polyval(cP[::-1], w)
        G = lambda w, poly=poly: mp.polyval(poly[::-1], w)
        vals = [mp.conj(P(a)) for a in zr]
        def Lf(w, zr=zr, vals=vals):
            s = mp.mpc(0)
            for i, a in enumerate(zr):
                t = vals[i]
                for j, b in enumerate(zr):
                    if j != i:
                        t *= (w - b) / (a - b)
                s += t
            return s
        Psi = lambda w: (mp.conj(P(w)) - Lf(w)) / G(w)
        z0 = mp.mpc(rng.normal(), rng.normal())
        hs = mp.mpf(10) ** (-20)
        dx = (Psi(z0 + hs) - Psi(z0 - hs)) / (2 * hs)
        dy = (Psi(z0 + 1j * hs) - Psi(z0 - 1j * hs)) / (2 * hs)
        dz = (dx - 1j * dy) / 2
        dzbar = (dx + 1j * dy) / 2
        nu0 = mp.conj(G(z0)) / G(z0)
        res = residue_formula(poly, {a: 1 for a in zr}, z0)
        zn = np.array([complex(a) for a in zr])
        q = pv_quadrature(zn, complex(z0), 0j, 1.0 + max(abs(complex(z0)), max(abs(zn))) + 0.5)
        out.append(f"n={n}: residue={mp.nstr(res, 10)}  dPsi/dz={mp.nstr(dz, 10)}  quadrature={q:.6f}"
                   f"  |dPsi/dzbar - nu|={mp.nstr(abs(dzbar - nu0), 3)}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace("check_residue.py", "out_check_residue.txt"), "w") as fh:
        fh.write(txt + "\n")
