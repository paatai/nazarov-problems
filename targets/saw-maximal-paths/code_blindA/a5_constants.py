"""Constants for A1 and A5 (evidence / arithmetic check only).

A5: q(eps) = sum_{G in B} eps^|G| <= eps + sum_{L>=4} (L-2) a_L eps^L,
with a_L = number of *-connected sets of size L containing the origin.
We compare the proof bound a_L <= e (8e)^(L-1) with exact a_L for small L
(computed by enumeration of fixed *-animals, Redelmeier's algorithm).
"""
from math import e, comb
from fractions import Fraction

def q_bound_analytic(eps):
    x = 8 * e * eps
    assert x < 1
    return eps + e * eps * x**3 * (2 - x) / (1 - x) ** 2

def q_bound_binom(eps, Lmax=200):
    s = eps
    for L in range(4, Lmax):
        s += (L - 2) * comb(8 * L, L - 1) * eps**L
    return s

STAR = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]

def count_fixed_star_animals(Lmax):
    """Redelmeier enumeration of fixed animals on the king's graph (8-neighbour square lattice).
    Returns list cnt[L] = number of fixed animals of size L (up to translation)."""
    cnt = [0] * (Lmax + 1)
    origin = (0, 0)
    # canonical: origin is the lowest cell in (y, x) lexicographic order
    def allowed(c):
        return (c[1] > 0) or (c[1] == 0 and c[0] >= 0)
    def rec(untried, cells, seen, depth):
        # untried: list of candidate cells
        while untried:
            c = untried.pop()
            cells.append(c)
            cnt[len(cells)] += 1
            if len(cells) < Lmax:
                new = []
                for dx, dy in STAR:
                    nb = (c[0] + dx, c[1] + dy)
                    if allowed(nb) and nb not in seen:
                        new.append(nb)
                for nb in new:
                    seen.add(nb)
                rec(untried + new, cells, seen, depth + 1)
                for nb in new:
                    seen.discard(nb)
            cells.pop()
    seen = {origin}
    rec([origin], [], seen, 0)
    return cnt

if __name__ == "__main__":
    # A1 constant
    print("A1: Hoeffding exponent coefficient for n>=8:", 50 / 256 * 8 / 9, " vs claimed 1/16 =", 1 / 16)
    for eps in [0.01, 0.005, 0.02, 0.03, 0.04]:
        try:
            qa = q_bound_analytic(eps)
        except AssertionError:
            qa = float('nan')
        print(f"eps={eps}: analytic bound q<={qa:.6f}, binomial-sum bound q<={q_bound_binom(eps):.6f}, 1/q={1/qa:.2f}")
    Lmax = 8
    cnt = count_fixed_star_animals(Lmax)
    print("fixed *-animals (polyplets) by size:", cnt[1:])
    aL = [L * cnt[L] for L in range(Lmax + 1)]
    print("a_L (containing origin):", aL[1:])
    print("binomial bound C(8L,L-1):", [comb(8 * L, L - 1) for L in range(1, Lmax + 1)])
    eps = 0.01
    exact_part = eps + sum((L - 2) * aL[L] * eps**L for L in range(4, Lmax + 1))
    print(f"eps=0.01: q (exact a_L up to L={Lmax}) ~= {exact_part:.8f}; tail beyond L={Lmax} bounded by",
          sum((L - 2) * comb(8 * L, L - 1) * eps**L for L in range(Lmax + 1, 200)))
