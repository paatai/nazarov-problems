"""Constants of the paper and a numerical check of Remark 9.2 (evidence only).

Single-threaded; runs in well under a second:  python3 constants.py
"""
import mpmath as mp

mp.mp.dps = 30
pi, e = mp.pi, mp.e

# Lemma 3.1(v): c1 = varphi(1), c2 = 1/(2 c1); Theorem 1.2: K0 = 4(1 + 32 sqrt2 c2^2 / e)
c1 = pi / 4 - mp.log(2) / 2
c2 = 1 / (2 * c1)
K0 = 4 * (1 + 32 * mp.sqrt(2) * c2**2 / e)
print("c1          =", mp.nstr(c1, 10))
print("c2          =", mp.nstr(c2, 10))
print("K0          =", mp.nstr(K0, 10))
print("(pi/2) K0   =", mp.nstr(pi / 2 * K0, 10), "(< 143)")
print("16 sqrt2 c2/e (smallest R in Lemma 4.8) =", mp.nstr(16 * mp.sqrt(2) * c2 / e, 6))
# Remark 4.11: the constant of the variant (not proved in the paper)
theta = mp.tan(e / (32 * c2**2)) ** 2
K = 16 * (1 + 8 * c2**2 / e) / (1 - theta)
print("dual variant: K =", mp.nstr(K, 8), " (pi/2) K =", mp.nstr(pi / 2 * K, 8))
# Proposition 1.7(a)
print("(1+sqrt5)/(2 sqrt2) =", mp.nstr((1 + mp.sqrt(5)) / (2 * mp.sqrt(2)), 8))
# Remark 7.2: pi beta^{-2}/sin(pi/p) <= 3 pi beta^{-2} exactly when 1/sin(pi/p) <= 3
print("p with 1/sin(pi/p) = 3:", mp.nstr(pi / mp.asin(mp.mpf(1) / 3), 6))


def Phi0(r):
    """varphi of Section 3."""
    return r * mp.atan(r) - mp.log(1 + r**2) / 2


# Remark 9.2: psi = normalized Szego kernel at r, beta = (1-r^2)^{1/2};
# V = sqrt2 * H * 1_I, |I| = ell = eps*log(1/eps), ell*Phi0(H) = 1/2.
# Exact: Q = (1+2H^2)^(-omega), omega = harmonic measure of I at r.
# Claimed bound (eps = 1-r <= 1/10): Q <= 2 e^2 pi^2 beta^4 log^2(sqrt2/beta).
print("\nRemark 9.2 check:")
print("   1-r        beta        omega       H          Q           bound       Q/bound   Q/beta^4")
for k in [1, 2, 3, 4, 6, 8, 12, 16]:
    eps = mp.mpf(10) ** (-k) if k > 1 else mp.mpf(1) / 10
    r = 1 - eps
    beta = mp.sqrt(1 - r**2)
    ell = eps * mp.log(1 / eps)
    H = mp.findroot(lambda h: ell * Phi0(h) - mp.mpf(1) / 2, 1 / (pi * ell) + 1)
    omega = 2 / pi * mp.atan((1 + r) / (1 - r) * mp.tan(pi * ell / 2))
    Q = (1 + 2 * H**2) ** (-omega)
    bound = 2 * e**2 * pi**2 * beta**4 * mp.log(mp.sqrt(2) / beta) ** 2
    assert ell * Phi0(H) - mp.mpf(1) / 2 < mp.mpf(10) ** (-20)
    assert Q <= bound
    assert 1 - omega <= 1 / mp.log(1 / eps)
    print("  ", mp.nstr(eps, 3).ljust(10), mp.nstr(beta, 4).ljust(11), mp.nstr(omega, 6).ljust(11),
          mp.nstr(H, 4).ljust(10), mp.nstr(Q, 4).ljust(11), mp.nstr(bound, 4).ljust(11),
          mp.nstr(Q / bound, 3).ljust(9), mp.nstr(Q / beta**4, 4))
print("all checks passed")
