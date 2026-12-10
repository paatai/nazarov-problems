"""Exact test of the Rolle chain behind Theorem C1 (Lemma 2.2 iterated), in exact rational arithmetic.

For a polynomial f with rational coefficients and k >= 1 put J_k(s) = int_0^s f(z) (s^2 - z^2)^(k-1) dz (a polynomial in s).
The constant term of f is adjusted so that J_k(1) = 0.  Claim tested (the inequality C1 rests on):
        S^-_(0,1)(f) >= S^-_(0,1)(J_k) + 1      whenever J_k is not identically 0.
S^- of a nonzero polynomial on (0,1) = number of roots of odd multiplicity in the open interval (0,1), computed exactly from a
square-free factorization and exact real-root counting.  Also tested: the intermediate links S^-(J_{j-1}) >= S^-(J_j) (+1 at the
top), and Lemma 2.1(c) in the form dJ_j/ds = 2 s (j-1) J_{j-1} (i.e. dJ_j/dt = (j-1) J_{j-1}, t = s^2) as polynomial identities.
Families: (R) random integer coefficients, degree 1..10; (S) structured f = prod (z - r_i) with 1..9 prescribed rational roots in
(0,1), plus a constant to enforce J_k(1) = 0; (T) near-tight cases with roots clustered near 1.
Run: nice -n 10 python3 exact_rolle.py   (writes exact_rolle.txt next to this file)
"""
import os
import random
import sympy as sp

z, s = sp.symbols("z s")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exact_rolle.txt")


def J(f, j):
    return sp.expand(sp.integrate(sp.expand(f * (s ** 2 - z ** 2) ** (j - 1)), (z, 0, s)))


def smin01(p, var):
    P = sp.Poly(p, var)
    if P.is_zero:
        return None
    cnt = 0
    for fac, mult in P.sqf_list()[1]:
        if mult % 2 == 0:
            continue
        r = fac.count_roots(0, 1)
        r -= int(fac.eval(0) == 0) + int(fac.eval(1) == 0)
        cnt += r
    return cnt


def enforce(fbody, k):
    c = sp.Symbol("c")
    f = fbody + c
    val = sp.integrate(sp.expand(f * (1 - z ** 2) ** (k - 1)), (z, 0, 1))
    cs = sp.solve(sp.Eq(val, 0), c)[0]
    return sp.expand(f.subs(c, cs))


def check(f, k, stats, tag):
    Js = {1: J(f, 1)}
    for j in range(2, k + 1):
        Js[j] = J(f, j)
        if sp.expand(sp.diff(Js[j], s) - 2 * s * (j - 1) * Js[j - 1]) != 0:
            stats["deriv_fail"] += 1
    assert sp.expand(Js[k].subs(s, 1)) == 0
    Sf = smin01(f, z)
    SJ = smin01(Js[k], s)
    if SJ is None:
        stats["Jzero"] += 1
        return
    stats["n"] += 1
    if Sf < SJ + 1:
        stats["viol"] += 1
        stats["examples"].append((tag, k, str(f), Sf, SJ))
    if Sf == SJ + 1:
        stats["tight"] += 1
    prev = SJ
    for j in range(k - 1, 0, -1):
        Sj = smin01(Js[j], s)
        need = prev + 1 if j == k - 1 else prev
        if Sj is None or Sj < need:
            stats["link_viol"] += 1
        prev = Sj
    if k >= 2 and smin01(f, z) < prev:
        stats["link_viol"] += 1
    key = (Sf, SJ)
    stats["hist"][key] = stats["hist"].get(key, 0) + 1


def main():
    random.seed(20261210)
    lines = []
    total_viol = 0
    for k in (1, 2, 3, 4):
        for fam, ntr in (("R", 150), ("S", 150), ("T", 60)):
            st = dict(n=0, viol=0, tight=0, Jzero=0, link_viol=0, deriv_fail=0, hist={}, examples=[])
            for _ in range(ntr):
                if fam == "R":
                    d = random.randint(1, 10)
                    body = sum(random.randint(-9, 9) * z ** i for i in range(1, d + 1))
                elif fam == "S":
                    m = random.randint(1, 9)
                    roots = sorted(sp.Rational(random.randint(1, 99), 100) for _ in range(m))
                    body = sp.expand(sp.prod([z - r for r in roots]) * random.choice([1, -1, 3, -7]))
                else:
                    m = random.randint(2, 7)
                    roots = sorted(1 - sp.Rational(1, random.randint(2, 60)) for _ in range(m))
                    body = sp.expand(sp.prod([z - r for r in roots]) * random.choice([1, -1]))
                f = enforce(body, k)
                check(f, k, st, fam)
            total_viol += st["viol"] + st["link_viol"] + st["deriv_fail"]
            hist = dict(sorted(st["hist"].items()))
            lines.append(f"k={k} family={fam}: tested={st['n']} (J_k==0: {st['Jzero']}), violations of S(f)>=S(J_k)+1: "
                         f"{st['viol']}, chain-link violations: {st['link_viol']}, dJ_j/dt identity failures: "
                         f"{st['deriv_fail']}, tight (S(f)=S(J_k)+1): {st['tight']}")
            lines.append(f"    histogram (S(f), S(J_k)): {hist}")
            for ex in st["examples"][:3]:
                lines.append(f"    VIOLATION example: {ex}")
            print(lines[-2], flush=True)
    lines.append(f"TOTAL violations (all kinds): {total_viol}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print(lines[-1])


if __name__ == "__main__":
    main()
