"""Touching OSC example with a rotation: T4R (constructor C, third pass).

T4R is T4 with the map of letter 1 rotated by 180 degrees about the centre of its grid square:
  S_0(z) = z/4,  S_1(z) = -z/4 + (1+i)/2,  S_2(z) = z/4 + 3(1+i)/4,  S_3(z) = z/4 + 3/4.
S_1 maps [0,1]^2 onto the grid square [1/4,1/2]^2 (0 -> (1+i)/2, 1+i -> (1+i)/4).  G = {1,-1}, sum r_j = 1.

Checks (exact rational arithmetic):
  (1) OSC with O = (0,1)^2: each S_j maps O onto an open grid square; the squares are pairwise disjoint.
  (2) touching: S_0(1+i) = S_1(1+i) = (1+i)/4 with 1+i = fix(S_2) in E; SSC fails.  Non-collinear: 0, 1, 1+i in E.
  (3) fix(S_1) = 2(1+i)/5 lies in O and E_1 lies in [1/4,1/2]^2 (margin 1/4), so u_0 = '1' (unbordered) is a
      good prefix: every word starting with 1 is good.
  (4) homothety words = words with an even number of 1's; W_K = W_id here (rotation by pi is not a cube root of 1).
      Certified Phi_K(w), Phi_C(w) for good homothety words, method of touching_T4.py / indep_cm.py
      (rounding not included).  Neither the paper (SSC) nor CU15 Theorem 4.1 (rotation-free) applies to T4R.
Output: touching_T4R.txt
"""
import sys
import time
from fractions import Fraction as Fr

import numpy as np

from touching_T4 import IFS, fmt


def exact_checks(out):
    h = Fr(1, 2)
    q = Fr(1, 4)

    def S(j, z):
        x, y = z
        if j == 0:
            return (x / 4, y / 4)
        if j == 1:
            return (-x / 4 + h, -y / 4 + h)
        if j == 2:
            return (x / 4 + 3 * q, y / 4 + 3 * q)
        return (x / 4 + 3 * q, y / 4)

    def img_square(j):
        xs = [S(j, (a, b))[0] for a in (0, 1) for b in (0, 1)]
        ys = [S(j, (a, b))[1] for a in (0, 1) for b in (0, 1)]
        return (min(xs), max(xs), min(ys), max(ys))

    sq = [img_square(j) for j in range(4)]
    out.append("exact: images of [0,1]^2: " + "; ".join("S_%d -> [%s,%s]x[%s,%s]" % (j, *sq[j]) for j in range(4)))
    disjoint = all(sq[i][1] <= sq[j][0] or sq[j][1] <= sq[i][0] or sq[i][3] <= sq[j][2] or sq[j][3] <= sq[i][2]
                   for i in range(4) for j in range(i + 1, 4))
    inside = all(0 <= s[0] and s[1] <= 1 and 0 <= s[2] and s[3] <= 1 for s in sq)
    out.append("exact: open image squares pairwise disjoint: %s; inside [0,1]^2: %s  -> OSC with O=(0,1)^2" % (disjoint, inside))
    fix2 = (Fr(1), Fr(1))
    assert S(2, fix2) == fix2
    t0, t1 = S(0, fix2), S(1, fix2)
    out.append("exact: S_0(1+i) = (%s,%s), S_1(1+i) = (%s,%s), equal = %s; 1+i = fix S_2 in E -> E_0, E_1 touch"
               % (*t0, *t1, t0 == t1))
    f1 = (Fr(2, 5), Fr(2, 5))
    assert S(1, f1) == f1
    out.append("exact: fix S_1 = (%s,%s) in (0,1)^2; E_1 in [1/4,1/2]^2, margin 1/4; 0 = fix S_0, 1 = fix S_3, 1+i = fix S_2"
               " in E, det = -1 -> not collinear" % f1)


def main():
    t0 = time.time()
    out = ["== T4R: S_0=z/4, S_1=-z/4+(1+i)/2, S_2=z/4+3(1+i)/4, S_3=z/4+3/4 (letter 1 rotated by pi); OSC with touching"]
    exact_checks(out)
    S = IFS([(0.25, 0, False), (-0.25, 0.5 + 0.5j, False), (0.25, 0.75 + 0.75j, False), (0.25, 0.75, False)])
    out.append("barycentre c = %s, second moment V = %.12f, diam bound D = %.9f (true diam = sqrt2 = %.9f)"
               % (fmt(S.c), S.V, S.D, np.sqrt(2)))
    out.append("-- good homothety words (even number of 1's, prefix 1, fixed point in O):")
    good = [(1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 2), (1, 1, 3), (1, 2, 1), (1, 3, 1)]
    for w in good:
        a, b, f = S.word(w)
        assert abs(a - abs(a)) < 1e-15 and not f, "not a homothety word"
        PK, eK, PC, eC, x = S.cm(w, eta=1e-10)
        assert 0 < x.real < 1 and 0 < x.imag < 1
        out.append("w=%-4s x_w=%s  Phi_K=%s (+-%.1e) |Phi_K|=%.6e  Phi_C=%s (+-%.1e)"
                   % (''.join(map(str, w)), fmt(x), fmt(PK), eK, abs(PK), fmt(PC), eC))
        sys.stdout.flush()
    out.append("twisted cyclic check: for a homothety word uv, (KF) gives Phi(vu) = eps_v Phi(uv); eps_1 = -1 (rotation by pi,"
               " omega^-3 = -1), so expected Phi(101) = -Phi(110) and Phi(011) = +Phi(110)")
    PK, eK, _, _, x = S.cm((0, 1, 1), eta=1e-10)
    out.append("w=011  x_w=%s  Phi_K=%s (+-%.1e)  [prefix 0, fixed point %s O]"
               % (fmt(x), fmt(PK), eK, "in" if (0 < x.real < 1 and 0 < x.imag < 1) else "not in"))
    out.append("elapsed %.1f s; bounds exclude floating-point rounding (~1e-14 relative)" % (time.time() - t0))
    with open(__file__.replace('.py', '.txt'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
