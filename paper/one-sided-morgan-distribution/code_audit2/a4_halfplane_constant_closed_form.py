"""Audit 2, check A4: the half-plane constant of Remark 4.6, by a closed form (Gamma functions) at 30 digits.

Remark 4.6: Carleman's formula in half-discs centred at 0 gives only
    B^{1/p} B'^{1/p'} > (2 pi/p) [(p-1)(q^2-1) J_q]^{1/q},  q = p',  J_s = int_0^pi sin^{s+1} = sqrt(pi) Gamma(s/2+1)/Gamma(s/2+3/2).
Independently, the condition that comes out of Carleman's formula plus Lemma R (arc term at most (c/pi) J_q R^{q-1},
negative half-line at most -(B'/pi) R^{q-1}/(q^2-1)) is B' > c_p(B) (q^2-1) J_q with c_p(B) = (p-1)(2pi/p)^q B^{-1/(p-1)}.
We check that the two forms define the same threshold, that it equals 2 pi at p = 2, and the ratios to b_2(p) quoted in
Remark 4.6 (3.20, 2.44, 2.00, 1.71, 1.49, 1.29) and in Section 8, item 8 (3.2005, 2.4391, 2, 1.7069, 1.4850, 1.2929).
"""
import mpmath as mp

mp.mp.dps = 30


def J(s):
    return mp.sqrt(mp.pi) * mp.gamma(s / 2 + 1) / mp.gamma(s / 2 + mp.mpf(3) / 2)


def b2(p):
    q = p / (p - 1)
    return 2 * mp.pi * mp.sin(mp.pi / q) / (p ** (1 / p) * q ** (1 / q))


def halfplane(p):
    q = p / (p - 1)
    return 2 * mp.pi / p * ((p - 1) * (q ** 2 - 1) * J(q)) ** (1 / q)


def threshold_from_cp(p):
    """Smallest B'^(1/q) B^(1/p) with B' > c_p(B)(q^2-1)J_q, computed at B = 1 by solving for B'."""
    q = p / (p - 1)
    B = mp.mpf(1)
    cp = (p - 1) * (2 * mp.pi / p) ** q * B ** (-1 / (p - 1))
    Bp = cp * (q ** 2 - 1) * J(q)
    return B ** (1 / p) * Bp ** (1 / q)


def main():
    print("A4. Half-plane constant of Remark 4.6 (closed form, 30 digits)")
    print(f"  J_s closed form vs quadrature at s=1.7: {mp.nstr(J(mp.mpf('1.7')), 20)} vs "
          f"{mp.nstr(mp.quad(lambda t: mp.sin(t) ** mp.mpf('2.7'), [0, mp.pi]), 20)}")
    for p in ['1.25', '1.5', '2', '3', '5', '10']:
        p = mp.mpf(p)
        h = halfplane(p)
        t = threshold_from_cp(p)
        print(f"  p={mp.nstr(p, 4):>5}: half-plane constant {mp.nstr(h, 12)}, from c_p form {mp.nstr(t, 12)}, "
              f"b_2(p) {mp.nstr(b2(p), 12)}, ratio {mp.nstr(h / b2(p), 8)}")
    print(f"  p=2: half-plane constant - 2 pi = {mp.nstr(halfplane(mp.mpf(2)) - 2 * mp.pi, 3)}")
    q = mp.mpf(10) / 9
    for R in [mp.mpf(10) ** 30, mp.mpf(10) ** 300, mp.mpf(10) ** 3000]:
        val = ((R ** (q - 1) - 1) / (q - 1) - (R ** (q + 1) - 1) / ((q + 1) * R ** 2)) / R ** (q - 1)
        print(f"  q=10/9: int_1^R (x^-2-R^-2) x^q dx / R^(q-1) at R=1e{int(mp.log10(R))}: {mp.nstr(val, 10)} "
              f"(limit 2/(q^2-1) = {mp.nstr(2 / (q ** 2 - 1), 10)})")


if __name__ == "__main__":
    main()
