"""Right-hand side of the residue formula (Theorem C) in 50-digit arithmetic.

(a) Ring with a gap, G_N = 1 + w + ... + w^(N-1): the formula at z0 = 1 and z0 = 0,
    compared with 1 - H_N and 1/N - 1/(N-1) (Theorem C).
(b) Two levels, G = w^N (w - a)^M at z0 = 0, compared with the closed form
    -(conj(a)/a)^(N+M+1) M / ((N+1)(N+M+1)) (Remark 5.2).

Residues are computed as Cauchy integrals over small circles by the trapezoidal rule, which
is exponentially accurate for these analytic integrands, so no closed form of a residue is
used.  Evidence only; run:  python3 residue_formula.py > residue_formula_output.txt
"""
import time

import mpmath as mp

mp.mp.dps = 50


def poly_from_roots(roots):
    """Coefficients (lowest degree first) of prod (w - r)."""
    c = [mp.mpc(1)]
    for r in roots:
        new = [mp.mpc(0)] * (len(c) + 1)
        for j, cj in enumerate(c):
            new[j + 1] += cj
            new[j] -= r * cj
        c = new
    return c


def peval(c, w):
    s = mp.mpc(0)
    for cj in reversed(c):
        s = s * w + cj
    return s


def antiderivative(c):
    return [mp.mpc(0)] + [cj / (j + 1) for j, cj in enumerate(c)]


def cauchy_residue(f, a, r, m=160):
    s = mp.mpc(0)
    for j in range(m):
        e = mp.expj(2 * mp.pi * j / m)
        s += r * e * f(a + r * e)
    return s / m


def residue_formula(c, zeros, z0):
    """sum over the distinct zeros a != z0 of G of conj(P(a) - P(z0)) Res_a 1/(G(w)(w - z0)^2)."""
    cp = antiderivative(c)
    f = lambda w: 1 / (peval(c, w) * (w - z0) ** 2)
    total = mp.mpc(0)
    for a in zeros:
        if abs(a - z0) < mp.mpf(10) ** (-30):
            continue
        dist = [abs(a - b) for b in zeros if abs(a - b) > mp.mpf(10) ** (-30)] + [abs(a - z0)]
        total += mp.conj(peval(cp, a) - peval(cp, z0)) * cauchy_residue(f, a, min(dist) / 3)
    return total


def main():
    t0 = time.time()
    print("(a) ring with a gap G_N = 1 + w + ... + w^(N-1); residue formula at 50 digits")
    for N in [2, 3, 4, 5, 6, 8, 10, 16, 32, 64]:
        c = [mp.mpc(1)] * N
        zeros = [mp.expj(2 * mp.pi * k / N) for k in range(1, N)]
        b1 = residue_formula(c, zeros, mp.mpc(1))
        b0 = residue_formula(c, zeros, mp.mpc(0))
        e1 = 1 - mp.harmonic(N)
        e0 = mp.mpf(1) / N - mp.mpf(1) / (N - 1)
        print(f"N={N:3d}  B(1) = {mp.nstr(b1.real, 20):>24}  (imag {mp.nstr(b1.imag, 2):>8})"
              f"  1-H_N = {mp.nstr(e1, 20):>24}  |diff| = {mp.nstr(abs(b1 - e1), 2)}")
        print(f"       B(0) = {mp.nstr(b0.real, 20):>24}  (imag {mp.nstr(b0.imag, 2):>8})"
              f"  1/N-1/(N-1) = {mp.nstr(e0, 20):>24}  |diff| = {mp.nstr(abs(b0 - e0), 2)}")
    print()
    print("(b) G = w^N (w-a)^M, z0 = 0: residue formula vs -(conj a/a)^(N+M+1) M/((N+1)(N+M+1))")
    cases = [(0, 1, mp.mpc("0.7", "0.2")), (0, 3, mp.mpc("-0.4", "0.9")), (1, 1, mp.mpc("0.3", "-1.1")),
             (2, 3, mp.mpc("-1.5", "-0.5")), (3, 2, mp.mpc("0.25", "0.6")), (5, 4, mp.mpc("2", "1"))]
    for (n0, m0, a) in cases:
        c = poly_from_roots([mp.mpc(0)] * n0 + [a] * m0)
        zeros = ([mp.mpc(0)] if n0 > 0 else []) + [a]
        val = residue_formula(c, zeros, mp.mpc(0))
        closed = -(mp.conj(a) / a) ** (n0 + m0 + 1) * m0 / ((n0 + 1) * (n0 + m0 + 1))
        print(f"N={n0} M={m0} a={mp.nstr(a, 4):>14}: formula = {mp.nstr(val, 15):>40}"
              f"  closed form = {mp.nstr(closed, 15):>40}  |diff| = {mp.nstr(abs(val - closed), 2)}")
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
