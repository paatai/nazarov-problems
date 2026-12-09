"""Exact (sympy) checks for constructor_A.md, sections 2-3.

(1) beta_{k,l} = 2 pi k l (P_{k+l-2}(0) - P_{k-1}(0) P_{l-1}(0)) for odd k, l:
    closed form 2 pi k l (-1)^{a+b} 4^{-(a+b)} [C(2a+2b, a+b) - C(2a,a) C(2b,b)], k = 2a+1, l = 2b+1;
    beta_{k,l} = 0 iff min(k,l) = 1; sign (-1)^{a+b} otherwise.
(2) Majorana / binary-form model: iota(Phi)(s,t) = Phi(s^2 - t^2, i(s^2 + t^2), 2 s t).
    (a) zeta(s,t) = (s^2-t^2, i(s^2+t^2), 2st) is a null vector;
    (b) iota : H_L (complex harmonic polynomials of degree L) -> binary forms of degree 2L is bijective (rank 2L+1);
    (c) iota(harm_{k+l}(Phi Psi)) = iota(Phi) iota(Psi), where harm_n = harmonic part in the Fischer decomposition
        (= proj_{k+l} of the product of the restrictions to S^2);
    (d) reality: for real Phi of degree L, iota(Phi)(-conj t, conj s) = (-1)^L conj(iota(Phi)(s,t)).
(3) Zonal coefficients c_n = C(2n,n)/4^n = mean of sin^{2n} over a period: c_{i+j} > c_i c_j for i, j >= 1 (and = for i or j = 0).
"""
import random
import sympy as sp

x1, x2, x3, s, t = sp.symbols('x1 x2 x3 s t')
X = (x1, x2, x3)
R2 = x1**2 + x2**2 + x3**2


def P0(k):
    return sp.legendre(k, 0)


def check_beta(kmax=41):
    nz = 0
    for k in range(1, kmax + 1, 2):
        for l in range(1, kmax + 1, 2):
            a, b = (k - 1) // 2, (l - 1) // 2
            beta = 2 * sp.pi * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))
            closed = 2 * sp.pi * k * l * (-1)**(a + b) * (sp.binomial(2 * a + 2 * b, a + b)
                                                          - sp.binomial(2 * a, a) * sp.binomial(2 * b, b)) / sp.Integer(4)**(a + b)
            assert sp.simplify(beta - closed) == 0, (k, l)
            if min(k, l) == 1:
                assert beta == 0, (k, l)
            else:
                assert beta != 0 and sp.sign(beta) == (-1)**(a + b), (k, l, beta)
                nz += 1
    print(f"(1) beta_(k,l): closed form verified, beta = 0 iff min(k,l) = 1, sign (-1)^((k+l-2)/2) otherwise; "
          f"odd k,l <= {kmax} ({nz} non-zero pairs)")
    for k in (3, 5, 7):
        print("    " + "  ".join(f"beta_({k},{l})={sp.nsimplify(2*sp.pi*k*l*(P0(k+l-2)-P0(k-1)*P0(l-1)))}"
                                    for l in (3, 5, 7)))


def harm_part(p, n):
    """Harmonic part h_n of a homogeneous polynomial p of degree n in R^3 (Fischer decomposition),
    h_n = sum_j (-1)^j |x|^{2j} Delta^j p / (4^j j! prod_{i=1}^j (n + 1/2 - i))."""
    out, D, coef = 0, p, sp.Integer(1)
    for j in range(0, n // 2 + 1):
        if j > 0:
            D = sum(sp.diff(D, v, 2) for v in X)
            coef = coef * sp.Rational(-1, 4 * j) / (n + sp.Rational(1, 2) - j)
        out += coef * R2**j * D
    out = sp.expand(out)
    assert sp.expand(sum(sp.diff(out, v, 2) for v in X)) == 0
    return out


def random_harmonic(n, rng, cplx=True):
    mons = [x1**i * x2**j * x3**(n - i - j) for i in range(n + 1) for j in range(n + 1 - i)]
    p = 0
    for m in mons:
        c = rng.randint(-3, 3) + (sp.I * rng.randint(-3, 3) if cplx else 0)
        p += c * m
    return harm_part(sp.expand(p), n)


def iota(P):
    return sp.expand(P.subs({x1: s**2 - t**2, x2: sp.I * (s**2 + t**2), x3: 2 * s * t}, simultaneous=True))


def check_majorana(nmax=6, trials=3):
    rng = random.Random(1)
    zeta = (s**2 - t**2, sp.I * (s**2 + t**2), 2 * s * t)
    assert sp.expand(sum(c**2 for c in zeta)) == 0
    for L in range(0, nmax + 1):
        # basis of complex harmonic polynomials of degree L: harmonic parts of monomials span H_L
        mons = [x1**i * x2**j * x3**(L - i - j) for i in range(L + 1) for j in range(L + 1 - i)]
        imgs = [sp.Poly(iota(harm_part(m, L)), s, t) for m in mons]
        rows = []
        for q in imgs:
            d = dict(q.terms())
            rows.append([d.get((2 * L - e, e), 0) for e in range(2 * L + 1)])
        rk = sp.Matrix(rows).rank()
        assert rk == 2 * L + 1, (L, rk)
    print(f"(2b) iota: H_L -> Bin_(2L) has rank 2L+1 (bijective) for L = 0..{nmax}")
    cnt = 0
    for k in range(1, nmax + 1):
        for l in range(1, nmax + 1 - k + 1):
            for _ in range(trials):
                Phi, Psi = random_harmonic(k, rng), random_harmonic(l, rng)
                h = harm_part(sp.expand(Phi * Psi), k + l)
                assert sp.expand(iota(h) - iota(Phi) * iota(Psi)) == 0
                cnt += 1
    print(f"(2c) iota(harm_(k+l)(Phi Psi)) = iota(Phi) iota(Psi): {cnt} random complex pairs, k + l <= {nmax + 1}")
    for L in range(1, 6):
        Phi = random_harmonic(L, rng, cplx=False)
        F = iota(Phi)
        lhs = sp.expand(F.subs({s: -sp.conjugate(t), t: sp.conjugate(s)}, simultaneous=True))
        rhs = sp.expand((-1)**L * sp.conjugate(F))
        assert sp.simplify(lhs - rhs) == 0
    print("(2d) reality condition F(-conj t, conj s) = (-1)^L conj F(s,t) verified for random real Phi, L = 1..5")


def check_zonal(nmax=60):
    c = [sp.binomial(2 * n, n) / sp.Integer(4)**n for n in range(2 * nmax + 1)]
    for i in range(0, nmax + 1):
        for j in range(0, nmax + 1):
            if i == 0 or j == 0:
                assert c[i + j] == c[i] * c[j]
            else:
                assert c[i + j] > c[i] * c[j]
    print(f"(3) c_(i+j) > c_i c_j for 1 <= i, j <= {nmax}, equality if i or j = 0")


if __name__ == "__main__":
    check_beta()
    check_majorana()
    check_zonal()
