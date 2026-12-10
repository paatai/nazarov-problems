"""Audit 2, check A2: the half-disc Jensen inequality (J) of Theorem 4.3 for the threshold example, p != 2.

For f = f_1 of Theorem 1.3 (q = p' <= 2, mu = 1), hat f = F_1 = E/(zeta - i) is analytic in the lower half-plane, so
the function G of Step 1 is G(zeta) = conj(F_1(conj zeta)), analytic in the upper half-plane. We take
H(w) = G(Z(w)) with Z(w) = e^{i(pi - gamma)} w^{1/q}, gamma = pi/q, exactly as in Step 3 (no eps-shift is needed here,
since G is continuous up to the real axis), and evaluate log|H| from the definition of E with complex arithmetic
(branch arg(-zeta) in [0, pi]). Checks:
  (a) boundary correspondence: Z(u) lies on the ray arg = pi - gamma for u > 0 and on R_- for u < 0;
  (b) H has no zeros in the closed half-disc, so (J) must be an identity; we integrate the three boundary pieces with
      the densities k_U, a_U of Lemma 2.2 and compare with log|H(i)|;
  (c) the ray piece grows like +(B'/pi) log U and the negative-axis piece like -(B'/pi) log U, with B' = mu sin(pi/q),
      while the arc piece stays bounded. At the threshold c_p(B_*) sin^q(gamma) = mu H_* sin^q(pi/q) = B', so the two
      log U coefficients of Step 7 are equal: the example saturates the proof for p != 2 (Remark 4.5 does this for p=2).
"""
import mpmath as mp

mp.mp.dps = 25


def make(q, mu=1):
    q = mp.mpf(q)
    mu = mp.mpf(mu)
    gam = mp.pi / q
    c = 1j * mu * mp.exp(1j * mp.pi / q)

    def logabsF1(zeta):
        m = -zeta
        r, th = abs(m), mp.arg(m)
        if th < 0:
            if th > -mp.mpf(10) ** (-20):
                th = mp.mpf(0)
            else:
                raise ValueError("outside the closed lower half-plane")
        val = c * r ** q * mp.exp(1j * q * th)
        return mp.re(val) - mp.log(abs(zeta - 1j))

    def Z(w):
        return mp.exp(1j * (mp.pi - gam)) * mp.power(w, 1 / q)

    def logabsH(w):
        z = Z(w)
        return logabsF1(mp.conj(z))

    return q, mu, gam, Z, logabsH


def kU(u, U):
    return (1 / (1 + u ** 2) - U ** 2 / (U ** 4 + u ** 2)) / mp.pi


def aU(t, U):
    Y = (U - 1 / U) / 2
    return Y * mp.sin(t) / (mp.pi * (mp.cos(t) ** 2 + Y ** 2))


def pieces(logabsH, U):
    brk = [mp.mpf(0)] + [mp.mpf(10) ** k for k in range(-3, int(mp.log10(U)) + 1) if mp.mpf(10) ** k < U] + [U]
    ray = mp.quad(lambda u: logabsH(mp.mpf(u) + 0j) * kU(u, U), brk)
    neg = mp.quad(lambda u: logabsH(-mp.mpf(u) + 0j) * kU(u, U), brk)
    arc = mp.quad(lambda t: logabsH(U * mp.exp(1j * t)) * aU(t, U), [0, mp.pi / 4, mp.pi / 2, 3 * mp.pi / 4, mp.pi])
    return ray, neg, arc


def main():
    print("A2. Half-disc Jensen inequality (J) for the threshold function H = G(Z(w)), mu = 1")
    for q in [1.25, 1.5, 1.75, 2.0]:
        qq, mu, gam, Z, logabsH = make(q)
        Bp = mu * mp.sin(mp.pi / qq)
        p = qq / (qq - 1)
        Hs = mp.sin(mp.pi / qq) ** (1 - qq)
        Bs = (2 * mp.pi) ** p / (p * (qq * mu * Hs) ** (p / qq))
        cp = (p - 1) * (2 * mp.pi / p) ** qq * Bs ** (-1 / (p - 1))
        print(f"  q={q}: B'={float(Bp):.6f}, B'/pi={float(Bp / mp.pi):.6f}, c_p(B_*) sin^q(gamma)={float(cp * mp.sin(gam) ** qq):.6f}")
        dev_ray = max(abs(mp.arg(Z(mp.mpf(u) + 0j)) - (mp.pi - gam)) for u in [0.01, 1, 7, 1e3, 1e6])
        dev_neg = max(min(abs(mp.arg(Z(-mp.mpf(u) + 0j)) - mp.pi), abs(mp.arg(Z(-mp.mpf(u) + 0j)) + mp.pi))
                      for u in [0.01, 1, 7, 1e3, 1e6])
        print(f"    (a) |arg Z(u) - (pi-gamma)| for u>0: {float(dev_ray):.1e};  |arg Z(u) - pi| for u<0: {float(dev_neg):.1e}")
        prev = None
        for U in [10, 100, 10 ** 4, 10 ** 6, 10 ** 8]:
            U = mp.mpf(U)
            ray, neg, arc = pieces(logabsH, U)
            lhs = logabsH(1j)
            line = (f"    U=1e{int(mp.log10(U))}: ray {float(ray):+11.5f}, negative axis {float(neg):+11.5f}, arc {float(arc):+.5f}, "
                    f"identity error {float(ray + neg + arc - lhs):+.1e}")
            if prev is not None:
                dl = mp.log(U) - mp.log(prev[0])
                line += f"; slopes in log U: ray {float((ray - prev[1]) / dl):.6f}, neg {float((neg - prev[2]) / dl):+.6f}"
            print(line)
            prev = (U, ray, neg)
    print("  Both slopes tend to +-B'/pi (the -log|Z+i| term only adds a bounded, convergent contribution), the arc piece")
    print("  tends to -mu cos(pi/q), and (J) is an identity: the log U coefficients of Step 7 balance exactly at the threshold.")


if __name__ == "__main__":
    main()
