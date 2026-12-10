"""Hostile audit B: further independent checks for constructor_B.md (mpmath tanh-sinh quadrature, 40 digits).
 (a) closed form behind Lemma 5.2: int_0^1 (1-x^2)^p (1+c x^2)^(-p-3/2) dx = beta_p (1+c)^(-1/2) for every c > -1
     (substitution x = y / sqrt(1 + c - c y^2)); this is T[u_b] = u_b with c = b R^2 s^2, including b < -R^-2.
 (b) Lemma 2.0 / Prop. 2.1: A'(1)/A(1) = (3-n) + (n-4) mu'/mu for profiles that are not ellipses
     (A(s) = s^(3-n) int_0^s g(z)(s^2-z^2)^((n-4)/2) dz; one-sided numerical derivative at s = 1).
 (c) Prop. 2.2: (A(s)/A(0) - 1)/s^2 -> (1 - R kappa_e)/2 as s -> 0.
 (d) Remark 3.6: 1 + (n-1) lambda_{2m} vanishes only for m = 1 (m <= 40, n = 3..30).
Run: python3 misc_checks.py > misc_checks.txt
"""
import mpmath as mp

mp.mp.dps = 40


def beta_p(p):
    return mp.sqrt(mp.pi) * mp.gamma(p + 1) / (2 * mp.gamma(p + mp.mpf(3) / 2))


def part_a():
    worst = mp.mpf(0)
    for n in range(3, 13):
        p = mp.mpf(n - 4) / 2
        for c in (mp.mpf("-0.99"), mp.mpf("-0.9"), mp.mpf("-0.5"), mp.mpf("0.25"), 1, 3, 20):
            I = mp.quad(lambda x: (1 - x * x) ** p * (1 + c * x * x) ** (-p - mp.mpf(3) / 2), [0, 1])
            err = abs(I / (beta_p(p) * (1 + c) ** mp.mpf(-0.5)) - 1)
            worst = max(worst, err)
    print(f"(a) closed form, n = 3..12, c in {{-0.99,-0.9,-0.5,0.25,1,3,20}}: max relative error {mp.nstr(worst, 3)}")


def A_of(g, n):
    p = mp.mpf(n - 4) / 2

    def A(s):
        return s ** (3 - n) * mp.quad(lambda z: g(z) * (s * s - z * z) ** p, [0, s])
    return A


def profiles(n):
    R, Z = mp.mpf(1), mp.mpf("0.7")
    superell = lambda z: (((1 - z * z) ** 2) / R ** 4 + z ** 4 / Z ** 4) ** (-mp.mpf(n - 1) / 4)
    rough = lambda z: 1 + mp.sqrt(abs(z)) + mp.mpf("0.3") * z * z
    return [("superellipse x^4+(y/0.7)^4=1", superell, 0), ("g = 1 + |z|^(1/2) + 0.3 z^2 (not from a body)", rough, None)]


def part_b():
    for n in range(5, 11):
        p = mp.mpf(n - 4) / 2
        for name, g, _ in profiles(n):
            A = A_of(g, n)
            dA = mp.diff(A, 1, direction=-1)
            mu = mp.quad(lambda z: g(z) * (1 - z * z) ** p, [0, 1])
            mup = mp.quad(lambda z: g(z) * (1 - z * z) ** (p - 1), [0, 1])
            lhs = dA / A(1)
            rhs = (3 - n) + (n - 4) * mup / mu
            print(f"(b) n={n:2d} {name}: A'(1)/A(1) = {mp.nstr(lhs, 15)}, formula = {mp.nstr(rhs, 15)},"
                  f" diff {mp.nstr(abs(lhs - rhs), 3)}")


def part_c():
    for n in (3, 4, 5, 6, 8):
        R, Z = mp.mpf(1), mp.mpf("0.7")
        ell = lambda z: ((1 - z * z) / R ** 2 + z * z / Z ** 2) ** (-mp.mpf(n - 1) / 2)
        sup = lambda z: (((1 - z * z) ** 2) / R ** 4 + z ** 4 / Z ** 4) ** (-mp.mpf(n - 1) / 4)
        for name, g, kap in (("ellipse", ell, R / Z ** 2), ("superellipse", sup, mp.mpf(0))):
            A = A_of(g, n)
            A0 = g(0) * beta_p(mp.mpf(n - 4) / 2)
            vals = [mp.nstr((A(s) / A0 - 1) / s ** 2, 10) for s in (mp.mpf("1e-2"), mp.mpf("1e-3"), mp.mpf("1e-4"))]
            print(f"(c) n={n} {name}: (A(s)/A(0)-1)/s^2 at s=1e-2,1e-3,1e-4: {vals}; predicted {mp.nstr((1 - R * kap) / 2, 10)}")


def part_d():
    bad = []
    for n in range(3, 31):
        for m in range(0, 41):
            lam = (-1) ** m * mp.gamma(m + mp.mpf(1) / 2) * mp.gamma(mp.mpf(n - 1) / 2) / (
                mp.gamma(mp.mpf(1) / 2) * mp.gamma(m + mp.mpf(n - 1) / 2))
            val = 1 + (n - 1) * lam
            if abs(val) < mp.mpf("1e-30"):
                bad.append((n, m))
    print(f"(d) zeros of 1+(n-1)lambda_2m for n=3..30, m=0..40: {sorted(set(m for _, m in bad))} (m values),"
          f" count {len(bad)} (expected: m = 1 for each n, i.e. 28)")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
