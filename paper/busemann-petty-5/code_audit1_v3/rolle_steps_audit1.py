"""Paper audit 1 (version 3): the Rolle chain of Lemma 6.6 / Theorem 6.7 for discontinuous data, exactly.

phi is a step function on (0,1) with rational breakpoints and values; a constant is added so that J_k(1) = 0, where
J_j(s) = int_0^s phi(z) (s^2 - z^2)^(j-1) dz = (j-1)! F_j(s^2)  (F_0 = phi(sqrt y)/(2 sqrt y) in the variable y = z^2, as in Lemma 6.5).
J_j is a continuous piecewise polynomial in s; its sign pattern on (0,1) is computed exactly (sign at the left end of every piece
from the first nonzero Taylor coefficient, and the number of interior roots of odd multiplicity by exact root counting).
Checked: S(phi) >= S(J_1) >= ... >= S(J_{k-1}) >= S(J_k) + 1 whenever J_k is not identically 0  (S = S^-_(0,1)).
Since S(F_j) = S(J_j) and S(F_0) = S(phi), this is the chain in the proof of Theorem 6.7 (Lemma 6.6 applied k times).
Families: random steps; steps with many zero pieces (zeros are discarded by S^-, and J_k may vanish identically, then skipped);
steps with alternating signs and breakpoints clustered near 1.  Discontinuous phi is the case the paper's polynomial test misses.
Run: python3 -B rolle_steps_audit1.py   (writes rolle_steps_audit1.txt next to this file)
"""
import os
import random
import sympy as sp

s, z, x = sp.symbols("s z x")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rolle_steps_audit1.txt")


def sgn(v):
    return 1 if v > 0 else (-1 if v < 0 else 0)


def pieces_J(bps, vals, j):
    """J_j on each [bps[i], bps[i+1]] as a polynomial in s."""
    ker = sp.expand((s ** 2 - z ** 2) ** (j - 1))
    prim = sp.integrate(ker, z)                                   # antiderivative in z, polynomial in s, z
    out = []
    for i in range(len(vals)):
        acc = 0
        for l in range(i):
            acc += vals[l] * (prim.subs(z, bps[l + 1]) - prim.subs(z, bps[l]))
        acc += vals[i] * (prim.subs(z, s) - prim.subs(z, bps[i]))
        out.append(sp.Poly(sp.expand(acc), s, domain="QQ"))
    return out


def sign_seq_piecewise(bps, polys):
    seq = []
    for i, p in enumerate(polys):
        a, b = bps[i], bps[i + 1]
        if p.is_zero:
            seq.append(0)
            continue
        q = sp.Poly(p.as_expr().subs(s, x + a), x, domain="QQ")
        coeffs = q.all_coeffs()[::-1]                             # lowest degree first
        start = next(sgn(c) for c in coeffs if c != 0)
        r = 0
        for fac, mult in p.sqf_list()[1]:
            if mult % 2 == 0:
                continue
            cnt = fac.count_roots(a, b)
            cnt -= int(fac.eval(a) == 0) + int(fac.eval(b) == 0)
            r += cnt
        cur = start
        seq.append(cur)
        for _ in range(r):
            cur = -cur
            seq.append(cur)
    return seq


def changes(seq):
    t = [v for v in seq if v != 0]
    return sum(1 for i in range(len(t) - 1) if t[i] != t[i + 1])


def make_phi(rng, fam):
    m = rng.randint(2, 12)
    if fam == "random":
        cuts = sorted(set(sp.Rational(rng.randint(1, 199), 200) for _ in range(m - 1)))
        vals = [sp.Rational(rng.randint(-9, 9), rng.randint(1, 4)) for _ in range(len(cuts) + 1)]
    elif fam == "zeros":
        cuts = sorted(set(sp.Rational(rng.randint(1, 199), 200) for _ in range(m - 1)))
        vals = [sp.Rational(rng.choice([0, 0, rng.randint(-9, 9)])) for _ in range(len(cuts) + 1)]
    else:                                                          # breakpoints clustered near 1
        cuts = sorted(set(1 - sp.Rational(1, rng.randint(2, 80)) for _ in range(m - 1)))
        vals = [sp.Rational((-1) ** i * rng.randint(1, 9)) for i in range(len(cuts) + 1)]
    return [sp.Integer(0)] + cuts + [sp.Integer(1)], vals


def main():
    rng = random.Random(20261210)
    lines = []
    total_viol = 0
    for k in (1, 2, 3, 4):
        Nk = sp.integrate((1 - z ** 2) ** (k - 1), (z, 0, 1))
        for fam, ntr in (("random", 120), ("zeros", 60), ("clustered", 60)):
            n = viol = tight = zero = 0
            hist = {}
            for _ in range(ntr):
                bps, vals = make_phi(rng, fam)
                # add the constant c with J_k(1) = 0
                Jk1 = sum(vals[i] * sp.integrate((1 - z ** 2) ** (k - 1), (z, bps[i], bps[i + 1])) for i in range(len(vals)))
                c = -Jk1 / Nk
                v2 = [v + c for v in vals]
                Ss = [changes(v2)]
                Js = [pieces_J(bps, v2, j) for j in range(1, k + 1)]
                assert Js[-1][-1].eval(1) == 0
                if all(p.is_zero for p in Js[-1]):
                    zero += 1
                    continue
                n += 1
                for j in range(1, k + 1):
                    Ss.append(changes(sign_seq_piecewise(bps, Js[j - 1])))
                ok = all(Ss[j] >= Ss[j + 1] for j in range(k - 1)) and Ss[k - 1] >= Ss[k] + 1
                if not ok:
                    viol += 1
                if Ss[0] == Ss[k] + 1:
                    tight += 1
                key = (Ss[0], Ss[k])
                hist[key] = hist.get(key, 0) + 1
            total_viol += viol
            lines.append(f"k={k} family={fam}: tested={n} (J_k identically 0: {zero}), chain violations: {viol}, "
                         f"tight S(phi)=S(J_k)+1: {tight}; histogram (S(phi), S(J_k)): {dict(sorted(hist.items()))}")
    lines.append(f"TOTAL chain violations: {total_viol}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
