#!/usr/bin/env python3
"""Exact test of Lemma 6.6 (Rolle step) and of the chain in the proof of Theorem 6.7 of Paper 95 v3,
for discontinuous data: phi is a step function on (0,1) with rational breakpoints and rational values.
Paper audit 2 of version 3; independent of the scripts of the third pass (which use polynomials or
continuous functions).

For j >= 1 let J_j(s) = int_0^s phi(z) (s^2 - z^2)^(j-1) dz.  In the variable t = s^2 these are, up to the
factors (j-1)!, the iterated integrals F_j of f(y) = phi(sqrt y)/(2 sqrt y) of Lemma 6.5, so the proof of
Theorem 6.7 gives, when J_k(1) = 0 and J_k is not identically zero,
    S(phi) >= S(J_1) >= ... >= S(J_{k-1}) >= S(J_k) + 1        (S = number of sign changes on (0,1)).
The last value of phi is chosen so that J_k(1) = 0.  Each J_j is a continuous piecewise polynomial with
rational coefficients; S(J_j) is computed exactly as the number of zeros in (0,1) at which the sign switches:
inside a piece, zeros of odd multiplicity (square-free decomposition and exact real-root counting); at a
breakpoint b with J_j(b) = 0, the one-sided signs from the first nonvanishing derivative of the left and right
polynomials.  Trials in which some J_j vanishes identically on a piece are skipped and counted.
"""
import random
import sympy as sp

s, z = sp.symbols("s z")
random.seed(1210)


def piece_polys(xs, cs, j):
    """Polynomials of J_j on the pieces [xs[p], xs[p+1]]."""
    ker = (s ** 2 - z ** 2) ** (j - 1)
    out = []
    acc = sp.Integer(0)
    for p in range(len(cs)):
        a, b = xs[p], xs[p + 1]
        P = sp.expand(acc + cs[p] * sp.integrate(ker, (z, a, s)))
        out.append(sp.Poly(P, s, domain="QQ"))
        acc = sp.expand(acc + cs[p] * sp.integrate(ker, (z, a, b)))
    return out


def one_sided_sign(P, b, side):
    """Sign of P just to the left (side=-1) or right (side=+1) of b; P not identically zero."""
    m = 0
    Q = P
    while Q.eval(b) == 0:
        Q = Q.diff(s)
        m += 1
    v = Q.eval(b)
    sg = 1 if v > 0 else -1
    return sg * (side ** m)


def odd_roots_open(P, a, b):
    """Number of distinct real roots of odd multiplicity of P in the open interval (a,b)."""
    cnt = 0
    for fac, mult in P.sqf_list()[1]:
        if mult % 2 == 1 and fac.degree() > 0:
            c = fac.count_roots(a, b)
            if fac.eval(a) == 0:
                c -= 1
            if fac.eval(b) == 0:
                c -= 1
            cnt += c
    return cnt


def sign_changes_pw(polys, xs):
    if any(P.is_zero for P in polys):
        return None
    total = 0
    for p, P in enumerate(polys):
        total += odd_roots_open(P, xs[p], xs[p + 1])
    for p in range(1, len(polys)):
        b = xs[p]
        if polys[p - 1].eval(b) == 0:          # continuity: then also polys[p].eval(b) == 0
            assert polys[p].eval(b) == 0
            if one_sided_sign(polys[p - 1], b, -1) != one_sided_sign(polys[p], b, +1):
                total += 1
    return total


def step_sign_changes(cs):
    v = [c for c in cs if c != 0]
    return sum(1 for i in range(1, len(v)) if (v[i] > 0) != (v[i - 1] > 0))


def trial(k, m, family):
    if family == "uniform":
        xs = sorted({sp.Rational(random.randint(1, 99), 100) for _ in range(m - 1)})
    else:   # breakpoints clustered near 1, where the extra sign change must occur
        xs = sorted({1 - sp.Rational(1, random.randint(2, 40)) for _ in range(m - 1)})
    xs = [sp.Integer(0)] + xs + [sp.Integer(1)]
    m = len(xs) - 1
    cs = [sp.Integer(random.randint(-5, 5)) for _ in range(m - 1)]
    if cs and cs[0] == 0:
        cs[0] = sp.Integer(random.choice([-3, -1, 1, 2]))
    # choose the last value so that J_k(1) = 0
    c = sp.Symbol("c")
    ker = (1 - z ** 2) ** (k - 1)
    J1 = sum(cs[p] * sp.integrate(ker, (z, xs[p], xs[p + 1])) for p in range(m - 1)) + c * sp.integrate(ker, (z, xs[m - 1], 1))
    clast = sp.solve(sp.Eq(J1, 0), c)[0]
    assert clast.is_Rational
    cs = cs + [clast]
    Js = {j: piece_polys(xs, cs, j) for j in range(1, k + 1)}
    assert Js[k][-1].eval(sp.Integer(1)) == 0
    S = {j: sign_changes_pw(Js[j], xs) for j in Js}
    if any(v is None for v in S.values()):
        return None
    return step_sign_changes(cs), S


def main():
    lines = ["Exact test of Lemma 6.6 and the Rolle chain of Theorem 6.7 (Paper 95 v3) for step functions phi",
             "S = exact number of sign changes on (0,1); J_k(1) = 0 enforced; claim: S(phi) >= S(J_1) >= ... >= S(J_k) + 1"]
    grand_viol = 0
    for k in (1, 2, 3, 4):
        for family, ntr in (("uniform", 120), ("near1", 60)):
            n = viol = link_viol = tight = skipped = 0
            hist = {}
            for _ in range(ntr):
                r = trial(k, random.randint(2, 8), family)
                if r is None:
                    skipped += 1
                    continue
                Sphi, S = r
                n += 1
                if Sphi < S[k] + 1:
                    viol += 1
                if Sphi == S[k] + 1:
                    tight += 1
                chain = [Sphi] + [S[j] for j in range(1, k + 1)]
                for j in range(1, k + 1):
                    need = chain[j] + (1 if j == k else 0)
                    if chain[j - 1] < need:
                        link_viol += 1
                key = (Sphi, S[k])
                hist[key] = hist.get(key, 0) + 1
            grand_viol += viol + link_viol
            hs = ", ".join(f"{a}->{b}:{c}" for (a, b), c in sorted(hist.items()))
            lines.append(f"k={k} ({family}): {n} step functions ({skipped} skipped), violations of S(phi)>=S(J_k)+1: {viol}, "
                         f"chain-link violations: {link_viol}, equality S(phi)=S(J_k)+1: {tight}")
            lines.append(f"    histogram S(phi)->S(J_k): {{{hs}}}")
    lines.append(f"TOTAL violations: {grand_viol}")
    text = "\n".join(lines)
    print(text)
    with open("exact_rolle_steps.txt", "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
