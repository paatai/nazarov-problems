"""Paper audit 1 (version 3): star-shaped polygons, exact rational arithmetic.

Checks the star-body part of Remark 6.3 and serves as a negative control for exact_crossing_audit1.py:
  (i)  for star-shaped polygons M, N (0 in the interior), with h the support functions of the convex hulls,
       S_cyc(h_M - h_N) <= S_cyc(rho_M - rho_N)            (first half of the proof of Lemma 6.2; should always hold);
  (ii) the reverse inequality fails in general; an exact polygonal version of the example of Remark 6.3 (a polygon of
       circumradius 11/10 with one vertex pulled in to radius 9/10, against a polygon inscribed in the unit circle) gives 0 and 2.
Here 1/rho_P(u) = <a_i, u>/b_i on the cone between consecutive vertex directions, where <a_i, x> = b_i is the line of the edge
between these vertices (b_i > 0), and h_P(u) = <v_j, u> on the normal cone of the hull vertex v_j.  Both differences are linear
on every cone of the merged fan, so the sign pattern on the circle is exact.
Run: python3 -B star_control_audit1.py   (writes star_control_audit1.txt next to this file; a few seconds)
"""
import os
import random
from fractions import Fraction as Fr
from functools import cmp_to_key

from exact_crossing_audit1 import cross, dot, cmp_dir, same_dir, hull, edge_normals, sgn, count_changes

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "star_control_audit1.txt")


def circ(t):
    t = Fr(t)
    return ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))          # exactly on the unit circle


def fan_h(V):
    """convex polygon V (ccw): list of (start ray, functional) with h = <v, u> on the cone after the ray."""
    n = edge_normals(V)
    m = len(V)
    return [(n[i - 1], V[i]) for i in range(m)]                    # cone from n_{i-1} to n_i belongs to vertex V[i]


def fan_invrho(P):
    """star-shaped polygon P (vertices in ccw angular order about 0): 1/rho = <a_i, u>/b_i between P[i] and P[i+1]."""
    m = len(P)
    out = []
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        nrm = (b[1] - a[1], -(b[0] - a[0]))
        c = dot(nrm, a)
        assert c > 0
        out.append((a, (nrm[0] / c, nrm[1] / c)))
    return out


def eval_fan(fan, u):
    """functional of the cone containing the direction u (u strictly inside a cone)."""
    m = len(fan)
    for i in range(m):
        ra, rb = fan[i][0], fan[(i + 1) % m][0]
        if cross(ra, rb) > 0:
            inside = cross(ra, u) > 0 and cross(u, rb) > 0
        else:
            inside = not (cross(rb, u) >= 0 and cross(u, ra) >= 0)
        if inside:
            return fan[i][1]
    raise ValueError


def S_cyc_diff(fanA, fanB):
    rays = [r for r, _ in fanA] + [r for r, _ in fanB]
    rays.sort(key=cmp_to_key(cmp_dir))
    R = []
    for r in rays:
        if not (R and same_dir(R[-1], r)):
            R.append(r)
    if len(R) > 1 and same_dir(R[0], R[-1]):
        R.pop()
    seq = []
    for i in range(len(R)):
        ua, ub = R[i], R[(i + 1) % len(R)]
        assert cross(ua, ub) > 0
        um = (ua[0] + ub[0], ua[1] + ub[1])
        fa, fb = eval_fan(fanA, um), eval_fan(fanB, um)
        d = (fa[0] - fb[0], fa[1] - fb[1])
        sa, sb = sgn(dot(d, ua)), sgn(dot(d, ub))
        seq.append(sa)
        if sa == 0 and sb == 0:
            seq.append(0)
        elif sa * sb < 0:
            seq += [sa, sb]
        else:
            seq.append(sa if sa != 0 else sb)
    return count_changes(seq, True)


def S_h(P, Q):
    return S_cyc_diff(fan_h(hull(P)), fan_h(hull(Q)))


def S_rho(P, Q):
    # sgn(rho_P - rho_Q) = sgn(1/rho_Q - 1/rho_P)
    return S_cyc_diff(fan_invrho(Q), fan_invrho(P))


def rand_star(rng, k):
    while True:
        ts = sorted(set(Fr(rng.randint(-400, 400), 100) for _ in range(k)))
        pts = [circ(t) for t in ts] + [(Fr(-1), Fr(0))]
        pts.sort(key=cmp_to_key(cmp_dir))
        ok = all(cross(pts[i], pts[(i + 1) % len(pts)]) > 0 for i in range(len(pts)))
        if not ok or len(pts) < 3:
            continue
        radii = [Fr(rng.randint(3, 20), 10) for _ in pts]
        return [(r * x, r * y) for (x, y), r in zip(pts, radii)]


def main():
    rng = random.Random(1210)
    lines = []
    viol = 0
    strict = 0
    n = 0
    for _ in range(2000):
        M, N = rand_star(rng, rng.randint(3, 14)), rand_star(rng, rng.randint(3, 14))
        sh, sr = S_h(M, N), S_rho(M, N)
        n += 1
        if sh > sr:
            viol += 1
        if sh < sr:
            strict += 1
    lines.append(f"(i) random star-shaped polygon pairs: {n}, violations of S_cyc(h_convM - h_convN) <= S_cyc(rho_M - rho_N): {viol}; "
                 f"strict inequality (reverse inequality fails) in {strict} pairs")
    # sanity: for convex pairs the two counts agree with this code as well
    agree = 0
    tot = 0
    for _ in range(500):
        M, N = rand_star(rng, rng.randint(3, 14)), rand_star(rng, rng.randint(3, 14))
        M, N = hull(M), hull(N)
        if len(M) < 3 or len(N) < 3:
            continue
        tot += 1
        agree += S_h(M, N) == S_rho(M, N)
    lines.append(f"    control with convex hulls of such polygons: {agree} of {tot} pairs have equal counts")
    # (ii) exact polygonal version of the example of Remark 6.3
    ts = [Fr(j, 8) for j in range(-24, 25)]                        # 49 points on the unit circle, plus (-1, 0)
    base = sorted(set([circ(t) for t in ts] + [(Fr(-1), Fr(0))]), key=cmp_to_key(cmp_dir))
    M = [(Fr(11, 10) * x, Fr(11, 10) * y) for x, y in base]
    j = len(M) // 3
    M[j] = (Fr(9, 10) * base[j][0], Fr(9, 10) * base[j][1])         # the notch
    tsN = [Fr(2 * j + 1, 16) for j in range(-24, 24)]
    N = sorted(set([circ(t) for t in tsN] + [(Fr(-1), Fr(0))]), key=cmp_to_key(cmp_dir))
    lines.append(f"(ii) notched polygon (circumradius 11/10, one vertex at radius 9/10, {len(M)} vertices) against a convex polygon "
                 f"inscribed in the unit circle ({len(N)} vertices): S_cyc(h_convM - h_N) = {S_h(M, N)}, S_cyc(rho_M - rho_N) = {S_rho(M, N)}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
