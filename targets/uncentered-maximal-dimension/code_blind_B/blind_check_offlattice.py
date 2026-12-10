"""Targeted exact test of the reduction R1(b) on inside-admissible squares WITHOUT a lattice corner.

Squares are generated with one side on a lattice line through a boundary edge or a boundary lattice point of V_*
(outer boundary, hole edges, hole corners touched at one point), with random rational offsets, so that generically no
corner is a lattice point. Admissibility is re-tested from the definition; F = int_Q w - |Q| is exact. The reduction
predicts F <= -865589/1051117748224 for side >= 1 and F < 0 for side < 1.
"""
import json
import random
import sys
from fractions import Fraction

sys.path.insert(0, '/workspace/targets/uncentered-maximal-dimension/code_blind_B')
import blind_check as bc  # noqa: E402
import blind_check_details as bd  # noqa: E402

BASE = '/workspace/targets/uncentered-maximal-dimension/code_B/'
BOUND = Fraction(-865589, 1051117748224)


def rnd_frac(rng, lo, hi, den):
    """Random element of (1/den)Z in [lo, hi], strictly positive."""
    return Fraction(rng.randrange(max(1, int(lo * den)), int(hi * den) + 1), den)


def gen(rng):
    """Random square with one side on a lattice line through dV_*; u in [0,1] slides it along that piece of dV_*,
    u = 0 or 1 giving contact at a single hole corner. Generic u leaves no corner on the lattice."""
    den = rng.choice([7, 11, 13, 64, 97, 1000003])
    kind = rng.randrange(5)
    smax = 30 if rng.randrange(5) else 127
    s = rnd_frac(rng, Fraction(1, 50), smax, den)
    if rng.randrange(4) == 0:
        s = rnd_frac(rng, Fraction(1, den), 1, den)
    assert s > 0
    u = Fraction(rng.randrange(0, den + 1), den)
    ha, hb = [(55, 63), (72, 63)][rng.randrange(2)]
    if kind == 0:   # below the hole, top side on y = hb
        return Fraction(ha + 1) - u * (s + 1), Fraction(hb) - s, s
    if kind == 1:   # right of the hole, left side on x = ha + 1
        return Fraction(ha + 1), Fraction(hb + 1) - u * (s + 1), s
    if kind == 2:   # above the hole, bottom side on y = hb + 1
        return Fraction(ha + 1) - u * (s + 1), Fraction(hb + 1), s
    if kind == 3:   # left of the hole, right side on x = ha
        return Fraction(ha) - s, Fraction(hb + 1) - u * (s + 1), s
    side = rng.randrange(4)  # outer boundary
    t = u * (128 - s) if s <= 128 else Fraction(0)
    return [(Fraction(0), t), (t, Fraction(0)), (128 - s, t), (t, 128 - s)][side] + (s,)


def main():
    rng = random.Random(7)
    hdr, mask, w = bc.load(BASE + 'cert_inside_L128_g16_h1.txt')
    tested = adm = lattice_corner = n_ge1 = n_lt1 = 0
    worst_ge1 = None
    worst_lt1 = None
    viol = 0
    while adm < 200000 and tested < 1000000:
        x, y, s = gen(rng)
        tested += 1
        if not bd.inside_admissible(mask, x, y, s):
            continue
        adm += 1
        if any(cx.denominator == 1 and cy.denominator == 1 for cx in (x, x + s) for cy in (y, y + s)):
            lattice_corner += 1
        F = bd.integral_exact(mask, w, x, y, s) - s * s
        if s >= 1:
            n_ge1 += 1
            if F > BOUND:
                viol += 1
            if worst_ge1 is None or F > worst_ge1[0]:
                worst_ge1 = (F, (x, y, s))
        else:
            n_lt1 += 1
            if F >= 0:
                viol += 1
            if worst_lt1 is None or F > worst_lt1[0]:
                worst_lt1 = (F, (x, y, s))
    res = dict(tested=tested, admissible=adm, admissible_side_ge1=n_ge1, admissible_side_lt1=n_lt1,
               with_lattice_corner=lattice_corner, violations_of_prediction=viol,
               max_F_side_ge1=str(worst_ge1[0]), max_F_side_ge1_float=float(worst_ge1[0]),
               at_ge1=[str(u) for u in worst_ge1[1]],
               max_F_side_lt1=str(worst_lt1[0]), max_F_side_lt1_float=float(worst_lt1[0]),
               at_lt1=[str(u) for u in worst_lt1[1]])
    print(json.dumps(res))
    json.dump(res, open('/workspace/targets/uncentered-maximal-dimension/code_blind_B/blind_check_offlattice_out.txt', 'w'),
              indent=1)


if __name__ == '__main__':
    main()
