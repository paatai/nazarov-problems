# Curated by Paata Ivanisvili
# Exact check of Claim 2 (first formula) for zonal harmonics: second t-derivative of S(K_t), h = 1 + t P(cos theta).
# Principal radii of a body of revolution: R1 = h'' + h, R2 = h + h' cot(theta) (d-2 times).
import sympy as sp

x, t = sp.symbols('x t', real=True)


def mean(p, d):
    # mean of a polynomial in x = cos(theta) for the uniform probability on S^{d-1}: only even moments
    p = sp.Poly(sp.expand(p), x)
    s = sp.Integer(0)
    for (k,), c in p.terms():
        if k % 2 == 0:
            m = sp.Integer(1)
            for j in range(k // 2):
                m *= sp.Rational(2 * j + 1, d + 2 * j)
            s += c * m
    return sp.nsimplify(s)


for d in (3, 4, 5, 7):
    for l in (2, 4, 6):
        P = sp.expand(sp.gegenbauer(l, sp.Rational(d - 2, 2), x))
        P1, P2 = sp.diff(P, x), sp.diff(P, x, 2)
        r1 = sp.expand(P + (1 - x**2) * P2 - x * P1)
        r2 = sp.expand(P - x * P1)
        # expansions to order t^2 of log f, f h, log(f h^{d+1})
        L1 = r1 + (d - 2) * r2 + (d + 1) * P
        L2 = -(r1**2 + (d - 2) * r2**2 + (d + 1) * P**2) / 2
        f1 = r1 + (d - 2) * r2
        f2 = (d - 2) * r1 * r2 + sp.Rational((d - 2) * (d - 3), 2) * r2**2
        w1 = f1 + P
        w2 = f2 + f1 * P
        W1, W2 = mean(w1, d), mean(w2, d)
        assert W1 == 0 and mean(L1, d) == 0
        S2 = mean(L2 + L1 * w1, d) - 2 * W2          # coefficient of t^2 in S(K_t) - S(B)
        lam = l * (l + d - 2)
        claim = sp.Rational((lam - d) * (lam - 2 * d), 2) * mean(P**2, d)
        # Funk eigenvalue on zonal harmonics: value at the equator over value at the pole
        rl = P.subs(x, 0) / P.subs(x, 1)
        form = sp.Integer(-1) ** (l // 2)
        for j in range(l // 2):
            form *= sp.Rational(2 * j + 1, d - 1 + 2 * j)
        print(d, l, "S2 - claim =", sp.simplify(S2 - claim), " r_l:", rl, form, " mu_l:", (d - 1) * rl)
