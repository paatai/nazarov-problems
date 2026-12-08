"""Direct numerical evaluation of the truncated Beurling transform B_D nu(z0), nu = conj(G)/G.

The principal value over a disc D = D(c, R) is computed in polar coordinates about z0:
  B_D nu(z0) = -(1/pi) int_0^{2pi} e^{-2i t} [ int_0^{r(t)} (nu(z0 + s e^{it}) - nu0(t)) ds/s
                                              + nu0(t) log r(t) ] dt,
where r(t) is the distance from z0 to the circle |w - c| = R in direction t and nu0(t) is the
radial limit of nu at z0 (the term with log(eps) integrates to zero).  Midpoint rule in t,
Gauss-Legendre panels graded towards s = 0 in s.  The result is compared with the residue
formula of Theorem C, evaluated here in double precision for simple zeros, and with the
closed forms of Theorem C and Remark 5.2.  Discs not centred at z0 are used on purpose.
Evidence only; run:  python3 pv_quadrature.py > pv_quadrature_output.txt
"""
import time

import numpy as np

XG, WG = np.polynomial.legendre.leggauss(10)


def pv_beurling(zeros, z0, c, R, mult0=0, nt=8192, npan=400):
    """B_{D(c,R)} nu(z0) for G(w) = (w - z0)^mult0 * prod_a (w - a)."""
    zeros = np.asarray(zeros, dtype=complex)
    t = (np.arange(nt) + 0.5) * 2 * np.pi / nt
    e = np.exp(1j * t)
    d = z0 - c
    p = (np.conj(d) * e).real
    r = -p + np.sqrt(p ** 2 + R ** 2 - abs(d) ** 2)
    gam = np.prod(z0 - zeros)
    phase0 = np.exp(-2j * mult0 * t)
    nu0 = np.conj(gam) / gam * phase0
    inner = np.zeros(nt, dtype=complex)
    for i in range(npan):
        a_, b_ = (i / npan) ** 2, ((i + 1) / npan) ** 2
        for x, wq in zip(XG, WG):
            s = a_ + (b_ - a_) * (x + 1) / 2
            w = z0 + s * r * e
            g = np.prod(w[:, None] - zeros[None, :], axis=1)
            inner += wq * (b_ - a_) / 2 * (np.conj(g) / g * phase0 - nu0) / s
    inner += nu0 * np.log(r)
    return -2.0 * np.mean(np.exp(-2j * t) * inner)


def residue_formula_simple(zeros, z0):
    """Theorem C for G = prod (w - a) with simple zeros a != z0 (double precision)."""
    zeros = np.asarray(zeros, dtype=complex)
    coeffs = np.poly(zeros)[::-1]                      # lowest degree first
    cp = np.concatenate([[0], coeffs / np.arange(1, len(coeffs) + 1)])
    P = lambda w: np.polyval(cp[::-1], w)
    total = 0j
    for k, a in enumerate(zeros):
        gprime = np.prod(np.delete(a - zeros, k))
        total += np.conj(P(a) - P(z0)) / (gprime * (a - z0) ** 2)
    return total


def main():
    t0 = time.time()
    print("(1) ring with a gap: quadrature over discs D(c,R) vs 1-H_N (z0=1) and 1/N-1/(N-1) (z0=0)")
    for N in [3, 5, 9]:
        zs = np.exp(2j * np.pi * np.arange(1, N) / N)
        HN = sum(1.0 / j for j in range(1, N + 1))
        for (c, R) in [(0.0, 4.0), (0.3 + 0.2j, 2.5), (-0.5 + 0.1j, 1.8)]:
            q1 = pv_beurling(zs, 1.0 + 0j, c, R)
            q0 = pv_beurling(zs, 0j, c, R)
            print(f"N={N} D(c={c},R={R}): B(1) ~ {q1.real:+.7f}{q1.imag:+.1e}i  [1-H_N = {1 - HN:+.7f}]"
                  f"   B(0) ~ {q0.real:+.7f}{q0.imag:+.1e}i  [1/N-1/(N-1) = {1 / N - 1 / (N - 1):+.7f}]")
    zs = np.exp(2j * np.pi * np.arange(1, 5) / 5)
    q = pv_beurling(zs, 1.0 + 0j, 1.0 + 0j, 0.9)
    print(f"control: N=5, disc D(1,0.9) not containing all zeros: B(1) ~ {q.real:+.6f}{q.imag:+.6f}i"
          f"  (differs from 1-H_5 = {1 - sum(1.0 / j for j in range(1, 6)):+.6f}, as it should)")
    print()
    print("(2) G = w^N (w-a)^M, z0 = 0, disc D(0.1-0.05i, 1.6): quadrature vs closed form of Remark 5.2")
    for (n0, m0, a) in [(0, 1, 0.5 + 0.4j), (1, 1, -0.6 + 0.2j), (2, 3, 0.1 - 0.7j), (3, 2, -0.45 - 0.45j)]:
        q = pv_beurling([a] * m0, 0j, 0.1 - 0.05j, 1.6, mult0=n0)
        closed = -(np.conj(a) / a) ** (n0 + m0 + 1) * m0 / ((n0 + 1) * (n0 + m0 + 1))
        print(f"N={n0} M={m0} a={a}: quadrature {q:.7f}   closed form {closed:.7f}   |diff| = {abs(q - closed):.1e}")
    print()
    print("(3) random polynomials with simple zeros: quadrature vs residue formula")
    rng = np.random.default_rng(20261208)
    for n in [3, 4, 6]:
        zs = (rng.normal(size=n) + 1j * rng.normal(size=n)) * 0.6
        z0 = complex(rng.normal() * 0.5, rng.normal() * 0.5)
        R = 1.0 + max(np.max(np.abs(zs)), abs(z0))
        q = pv_beurling(zs, z0, 0j, R)
        q2 = pv_beurling(zs, z0, 0.2 + 0.1j, R + 0.5)
        f = residue_formula_simple(zs, z0)
        print(f"n={n} z0={z0:.3f}: quadrature D(0,{R:.2f}) {q:.7f}; D(0.2+0.1i,{R + 0.5:.2f}) {q2:.7f};"
              f"  formula {f:.7f}  max|diff| = {max(abs(q - f), abs(q2 - f)):.1e}")
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
