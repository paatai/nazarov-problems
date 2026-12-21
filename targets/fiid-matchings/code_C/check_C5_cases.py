"""Machine check of the case analysis in the proof of Proposition C5 (constructor_C.md, §6).

For every generating set S = T0 u T0^{-1} (|T0| <= 3, translation window [-R, R]^2) of p3m1 and p31m, determine which
case (a), (b), (c), (d1), (d2) of the proof applies and verify the specific criterion used there:
  (a)  S contains a reflection                                   (Lemma L0)
  (b)  S contains rotations of order 3 with different centres    (constructor_B Thm 3.1)
  (c)  S contains a rotation of order 3 and a translation        (constructor_B Thm 6.4 inside the p3 subgroup)
  (d1) S meets the rotations exactly in {r, r^{-1}} and the rest are glides: for every glide g in S, <r, g> has a
       rank-2 lattice and det(g) = -1                            (Corollary C4.1(a))
  (d2) S has no rotation: there are glides g, h in S with different linear parts, <g, h> has a rank-2 lattice and
       Cay(<g,h>, {g^{+-1}, h^{+-1}}) is bipartite               (BKS Thm 1.4 + J1)
Run: python3 -B check_C5_cases.py [R]
"""

import sys
from collections import Counter
from itertools import combinations

import wallpaper as W
import enumerate_gensets as E


def centre_key(r):
    """Fixed point of a rotation x -> Mx + v, as an exact rational pair (numerators over 3*D)."""
    M, v = r
    # (I - M) c = v / D  ->  c = (I - M)^{-1} v / D; det(I - M) = 3 for rotations of order 3
    a, b = 1 - M[0][0], -M[0][1]
    c, d = -M[1][0], 1 - M[1][1]
    det = a * d - b * c
    assert det == 3
    x = d * v[0] - b * v[1]
    y = -c * v[0] + a * v[1]
    return (x, y)


def check(name, R):
    an = E.Analyzer(name)
    reps = sorted(E.reps_up_to_inverse(W.elements(name, R)))
    cases = Counter()
    failures = []
    for k in range(1, 4):
        for T0 in combinations(reps, k):
            if not W.generates(name, list(T0)):
                continue
            S = E.sym(T0)
            kinds = [W.kind(s) for s in S]
            rots = [s for s in S if W.kind(s) == 'rot3']
            trans = [s for s in S if W.kind(s) == 'trans']
            glides = [s for s in S if W.kind(s) == 'glide']
            if 'refl' in kinds:
                cases['a'] += 1
                continue
            if len({centre_key(r) for r in rots}) >= 2:
                cases['b'] += 1
                continue
            if rots and trans:
                cases['c'] += 1
                continue
            if rots:
                r = rots[0]
                ok = bool(glides) and all(s in rots or W.kind(s) == 'glide' for s in S)
                for g in glides:
                    K = an.sub(tuple(sorted([r, g])))
                    ok = ok and K.rank() == 2 and W.det(g[0]) == -1 and an.crit_C4(tuple(sorted([r, g])))
                cases['d1'] += 1
                if not ok:
                    failures.append(('d1', T0))
                continue
            found = False
            for g, h in combinations(glides, 2):
                if g[0] == h[0]:
                    continue
                U = tuple(sorted([g, h]))
                if an.sub(U).rank() == 2 and an.bipartite(U):
                    found = True
                    break
            cases['d2'] += 1
            if not found:
                failures.append(('d2', T0))
    print('%-5s R=%d cases %s failures %d' % (name, R, dict(sorted(cases.items())), len(failures)))
    for f in failures[:5]:
        print('   FAIL', f)
    return not failures


if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    ok = all([check('p3m1', R), check('p31m', R)])
    print('ALL CASES VERIFIED' if ok else 'FAILURES FOUND')
