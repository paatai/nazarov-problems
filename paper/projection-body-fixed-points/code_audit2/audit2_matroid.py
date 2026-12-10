"""Paper auditor 2: Weil's theorem in R^3 on all spanning subsets of size 3..7 of the 13
directions of {-1,0,1}^3 (Remark 3.11 / Sec. 6.1 of main.tex v1), with exact integer
directions and random generator lengths.

For Z = sum l_i [-d_i, d_i] (d_i unit), Lemma 3.8 gives Pi Z = sum_H |Z_H| [-n_H, n_H],
with |Z_H| = 4 sum_{i<j in H} |a_i x a_j| (zonogon area).  Directions are kept as primitive
integer vectors, so the matroid computations are exact.  Checks, per subset:
  (P2)  Pi^2 Z = c Z  (same direction set, constant length ratio);
  (=)   number of planes spanned h(Z) equals the number of directions N(Z);
  (NP)  N-1 of the directions are coplanar (near-pencil), the de Bruijn--Erdos equality case.
Also re-derives the count of non-spanning subsets and the number 691 of solutions.
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(13)
out = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    out.append(s)


def canon(v):
    v = tuple(int(x) for x in v)
    g = 0
    for x in v:
        g = math.gcd(g, abs(x))
    v = tuple(x // g for x in v)
    for x in v:
        if x != 0:
            return v if x > 0 else tuple(-y for y in v)
    raise ValueError("zero vector")


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def is_zero(v):
    return all(x == 0 for x in v)


def Pi(gens):
    """gens: dict primitive-direction -> length (float).  Returns Pi Z in the same form."""
    dirs = list(gens)
    planes = {}
    for a, b in itertools.combinations(dirs, 2):
        nrm = canon(cross(a, b))
        planes.setdefault(nrm, set()).update([a, b])
    res = {}
    for nrm, members in planes.items():
        mem = list(members)
        area = 0.0
        for a, b in itertools.combinations(mem, 2):
            va = np.array(a, float); vb = np.array(b, float)
            ua = va / np.linalg.norm(va) * gens[a]; ub = vb / np.linalg.norm(vb) * gens[b]
            area += 4 * np.linalg.norm(np.cross(ua, ub))
        res[nrm] = res.get(nrm, 0.0) + area
    return res, len(planes)


def rank3(dirs):
    return np.linalg.matrix_rank(np.array(dirs, float)) == 3


D13 = sorted({canon(v) for v in itertools.product([-1, 0, 1], repeat=3) if any(v)})
assert len(D13) == 13
n_sub = n_span = n_sol = n_eq = n_np = mism = 0
for k in range(3, 8):
    for S in itertools.combinations(D13, k):
        n_sub += 1
        if not rank3(S):
            continue
        n_span += 1
        gens = {d: rng.uniform(0.3, 2.0) for d in S}
        P1, h = Pi(gens)
        P2, _ = Pi(P1)
        sol = set(P2) == set(gens)
        if sol:
            ratios = np.array([P2[d] / gens[d] for d in gens])
            sol = bool(np.max(ratios) / np.min(ratios) - 1 < 1e-9)
        eq = (h == len(S))
        nearp = any(not rank3([d for d in S if d != x]) for x in S)
        n_sol += sol; n_eq += eq; n_np += nearp
        mism += not (sol == eq == nearp)
say(f"subsets of size 3..7: {n_sub}; spanning: {n_span} (paper: 5671); non-spanning: {n_sub - n_span}")
say(f"(P2) solutions: {n_sol} (paper: 691); h(Z) = N(Z): {n_eq}; near-pencils: {n_np}; mismatches: {mism}")
say("count of near-pencils by hand: spanning triples 246 + (9*4*9 + 4*1*10) quadruples + 9*9 quintuples = "
    f"{246 + 9*4*9 + 4*10 + 81}")

# the example generator counts quoted in Sec. 6.1
ex = {
    "cube": {(1, 0, 0): 1.0, (0, 1, 0): 1.0, (0, 0, 1): 1.0},
    "rhombic dodecahedron": {(1, 1, 1): 1.0, (1, 1, -1): 1.0, (1, -1, 1): 1.0, (1, -1, -1): 1.0},
    "prism + generator in a vertical plane": {(1, 0, 0): 1.0, (0, 1, 0): 0.7, (1, 1, 0): 0.9, (0, 0, 1): 1.1, (1, 0, 1): 0.5},
}
for name, g in ex.items():
    P1, h0 = Pi(g)
    P2, h1 = Pi(P1)
    say(f"{name}: N(Z), N(Pi Z), N(Pi^2 Z) = {len(g)}, {len(P1)}, {len(P2)}")

with open(__file__.replace(".py", ".txt"), "w") as fh:
    fh.write("\n".join(out) + "\n")
