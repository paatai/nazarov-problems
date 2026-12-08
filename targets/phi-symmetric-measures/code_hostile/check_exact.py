"""Hostile-audit sanity checks in exact integer arithmetic (evidence only, not proofs).

A. Three-coset configurations mu_w (Proposition H). Points of A' = A + Zv are written as (m*w1 + n*w2)/3 with integers
   m = n (mod 3); the coset index is j = m mod 3, and |(m*w1+n*w2)/3|^2 = (m^2+m*n+n^2)/9. A sphere around x is balanced
   (Corollary T.2(d)) iff the weighted sum of the integer vectors (m,n) of x - y over the shell vanishes.
B. Controls: a perturbed honeycomb, the triangular lattice A' with weights depending on a non-invariant function.
C. Prior art: D_3^+ = D_3 u (1/2 + D_3) (diamond). Coordinates doubled to stay integral.
D. The honeycomb is not point-symmetric: 2v - 0 = 2v lies in the coset A + 2v.
"""
from collections import defaultdict
import itertools


def shells_A(weights, centre, R2max, box):
    """Weighted shell sums around `centre` (an (m,n) pair) for mu_w, shells with 9|x-y|^2 <= R2max."""
    cm, cn = centre
    sums = defaultdict(lambda: [0, 0])
    for m in range(-box, box + 1):
        for n in range(-box, box + 1):
            if (m - n) % 3:
                continue
            w = weights[m % 3]
            if w == 0 or (m, n) == centre:
                continue
            dm, dn = cm - m, cn - n
            q = dm * dm + dm * dn + dn * dn
            if q <= R2max:
                s = sums[q]
                s[0] += w * dm
                s[1] += w * dn
    return sums


def check_A(weights, R2max=2000, box=60):
    worst = 0
    nshell = 0
    centres = [(m, n) for m in range(-6, 7) for n in range(-6, 7) if (m - n) % 3 == 0 and weights[m % 3] > 0]
    for c in centres:
        sums = shells_A(weights, c, R2max, box)
        nshell += len(sums)
        for v in sums.values():
            worst = max(worst, abs(v[0]) + abs(v[1]))
    return len(centres), nshell, worst


def check_perturbed_honeycomb(R2max=600, box=40):
    """Honeycomb (weights 1,1,0) with the atom at (m,n)=(1,1) (the point v) given weight 2: must fail somewhere."""
    worst = 0
    for c in [(0, 0), (3, 0), (0, 3), (4, 1), (-2, -2)]:
        cm, cn = c
        sums = defaultdict(lambda: [0, 0])
        for m in range(-box, box + 1):
            for n in range(-box, box + 1):
                if (m - n) % 3 or (m, n) == c:
                    continue
                w = (1, 1, 0)[m % 3]
                if (m, n) == (1, 1):
                    w = 2
                if w == 0:
                    continue
                dm, dn = cm - m, cn - n
                q = dm * dm + dm * dn + dn * dn
                if q <= R2max:
                    sums[q][0] += w * dm
                    sums[q][1] += w * dn
        for v in sums.values():
            worst = max(worst, abs(v[0]) + abs(v[1]))
    return worst


def check_D3plus(R2max=200, box=20):
    """Doubled coordinates: 2*D3 = {even integer vectors with sum = 0 mod 4}, 2*(1/2 + D3) = 1 + 2*D3.
    Shells with q <= 200 have |d_i| <= 14 and the centres have |c_i| <= 3, so box = 20 avoids truncation."""
    pts = []
    for p in itertools.product(range(-box, box + 1), repeat=3):
        if all(c % 2 == 0 for c in p) and (sum(p) // 2) % 2 == 0:
            pts.append(p)
        if all(c % 2 == 1 for c in p) and ((sum(p) - 3) // 2) % 2 == 0:
            pts.append(p)
    pset = set(pts)
    worst = 0
    centres = [(0, 0, 0), (1, 1, 1), (2, 2, 0), (3, 3, 1)]
    for c in centres:
        assert c in pset
        sums = defaultdict(lambda: [0, 0, 0])
        for p in pts:
            if p == c:
                continue
            d = tuple(ci - pi for ci, pi in zip(c, p))
            q = sum(x * x for x in d)
            if q <= R2max:
                for i in range(3):
                    sums[q][i] += d[i]
        for v in sums.values():
            worst = max(worst, sum(abs(x) for x in v))
    point_symmetric = all(tuple(2 * yi - xi for xi, yi in zip(x, y)) in pset
                          for x in [(0, 0, 0)] for y in [(1, 1, 1)])
    return worst, point_symmetric


def main():
    print("A. Proposition H, exact shell sums (max |sum| over shells; 0 means balanced)")
    for w in [(1, 1, 0), (1, 2, 0), (1, 2, 3), (5, 1, 1), (7, 0, 0), (1, 1, 1), (2, 3, 0)]:
        nc, ns, worst = check_A(w)
        print(f"  w={w}: {nc} centres, {ns} shells, worst |shell sum| = {worst}")
    print("B. Control: honeycomb with one atom doubled; worst |shell sum| =", check_perturbed_honeycomb())
    worst, ps = check_D3plus()
    print(f"C. D_3^+ (diamond, doubled coordinates): worst |shell sum| = {worst}; "
          f"2y - x in set for x=0, y=(1,1,1)/2: {ps}")
    m, n = 2, 2
    print(f"D. 2v has (m,n)=({m},{n}); coset index {m % 3} (the honeycomb uses cosets 0 and 1)")


if __name__ == "__main__":
    main()
