"""Exact check of Theorem C (integers and fractions only).

K0 = conv of the 38 points (+-40,+-40,+-40), perm(+-70,0,0), perm(+-53,+-27,+-27).

Steps
 1. brute-force hull: every triple of points -> primitive integer normal n; the plane
    is a facet plane iff <n,p> <= b for all points;
 2. volume = (1/6) sum over facets of fan-triangulation determinants;
 3. central section by n^perp: intersect ALL segments [p,q] of the point set with n^perp
    (this set of points spans the section, since the section is conv of
    edge-plane intersections and all segments lie in K0), take the planar hull of the
    projection to a coordinate plane, shoelace area;
 4. for every facet normal n: h(n)*A(n/|n|)/|n| = h(n)*area_j/|n_j| is rational.
By the reduction in the report (Busemann's theorem on the convexity of 1/A),
the minimum of h_K*A_K over the sphere is attained at a facet normal.
"""
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import gcd

pts = set(product((40, -40), repeat=3))
for s in (70, -70):
    pts |= set(permutations((s, 0, 0)))
for a, b, c in product((53, -53), (27, -27), (27, -27)):
    pts |= set(permutations((a, b, c)))
pts = sorted(pts)
assert len(pts) == 38


def sub(p, q): return tuple(a - b for a, b in zip(p, q))
def dot(p, q): return sum(a * b for a, b in zip(p, q))
def cross(p, q):
    return (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
def det3(p, q, r): return dot(p, cross(q, r))


def hull2(P):
    P = sorted(set(P))
    def half(Q):
        out = []
        for p in Q:
            while len(out) > 1 and (out[-1][0]-out[-2][0])*(p[1]-out[-2][1]) - (out[-1][1]-out[-2][1])*(p[0]-out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(P) + half(P[::-1])


def area2(P):
    H = hull2(P)
    return abs(sum(H[i][0]*H[(i+1) % len(H)][1] - H[(i+1) % len(H)][0]*H[i][1] for i in range(len(H)))) / Fr(2)


facets = {}
for p, q, r in combinations(pts, 3):
    n = cross(sub(q, p), sub(r, p))
    g = gcd(gcd(n[0], n[1]), n[2])
    if g == 0:
        continue
    n = tuple(c // g for c in n)
    b = dot(n, p)
    if b < 0:
        n, b = tuple(-c for c in n), -b
    assert b != 0 or max(dot(n, t) for t in pts) > 0
    if b > 0 and all(dot(n, t) <= b for t in pts):
        facets[n] = b

on = {n: [p for p in pts if dot(n, p) == b] for n, b in facets.items()}
verts = [p for p in pts if sum(p in v for v in on.values()) >= 3]

vol = Fr(0)
nedges = 0
for n, V in on.items():
    j = max(range(3), key=lambda i: abs(n[i]))
    k = [i for i in range(3) if i != j]
    order = hull2([(p[k[0]], p[k[1]]) for p in V])
    back = {(p[k[0]], p[k[1]]): p for p in V}
    cyc = [back[q] for q in order]
    nedges += len(cyc)
    vol += sum(abs(det3(cyc[0], cyc[i], cyc[i+1])) for i in range(1, len(cyc)-1))
vol /= 6
print("points 38, vertices %d, facets %d, edges %d, Euler %d" % (len(verts), len(facets), nedges // 2, len(verts) - nedges // 2 + len(facets)))
print("volume", vol)


def section(n):
    """points spanning K0 cap n^perp"""
    val = [dot(n, p) for p in pts]
    S = [p for p, v in zip(pts, val) if v == 0]
    S = [tuple(Fr(c) for c in p) for p in S]
    for i in range(len(pts)):
        for j in range(len(pts)):
            if val[i] > 0 > val[j]:
                t = Fr(val[i], val[i] - val[j])
                S.append(tuple(a + t*(b-a) for a, b in zip(pts[i], pts[j])))
    return S


def product_value(n):
    """h_K(n) A_K(n/|n|)/|n|, a rational number, homogeneous of degree 0"""
    h = max(dot(n, p) for p in pts)
    S = section(n)
    vals = set()
    for j in range(3):
        if n[j]:
            k = [i for i in range(3) if i != j]
            vals.add(h * area2([(p[k[0]], p[k[1]]) for p in S]) / abs(n[j]))
    assert len(vals) == 1          # the three coordinate projections agree
    return vals.pop()


if __name__ == "__main__":
    orbit = {}
    for n in facets:
        orbit.setdefault(tuple(sorted(map(abs, n))), []).append(n)
    best = None
    for key, ns in sorted(orbit.items()):
        q = {product_value(n) / vol for n in ns}
        assert len(q) == 1
        q = q.pop()
        print("facet normals of type", key, "number", len(ns), "h =", facets[ns[0]], " h*A/|K| =", q, "=", float(q))
        best = q if best is None else min(best, q)
    print("minimum over facet normals", best, float(best))
    print("|K0| == 965680 :", vol == 965680)
    print("minimum == 2191455/2921182 :", best == Fr(2191455, 2921182), "  > 3/4 :", best > Fr(3, 4), " excess", best - Fr(3, 4))
    print("2*minimum == 2191455/1460591 :", 2*best == Fr(2191455, 1460591), " > 3/2 :", 2*best > Fr(3, 2))
