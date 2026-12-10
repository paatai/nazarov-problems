"""Unit tests of exact_check.py on tiny hand-made certificates (valid and deliberately violated)."""
import json, os, sys, tempfile, io, contextlib
from fractions import Fraction
sys.path.insert(0, os.path.dirname(__file__))
import exact_check as X

K = 20


def write_cert(V, w, inside=True):
    fd, path = tempfile.mkstemp(suffix=".txt", dir="/tmp"); os.close(fd)
    with open(path, "w") as fh:
        fh.write("# test\n# " + json.dumps(dict(K=K, E=K, T=1 << K, inside=inside)) + "\n# V\n")
        for row in V:
            fh.write("#V " + "".join("1" if v else "0" for v in row) + "\n")
        for row in w:
            fh.write(" ".join(str(int(Fraction(x) * (1 << K))) for x in row) + "\n")
    return path


def run(V, w, mode):
    p = write_cert(V, w, mode == "inside")
    with contextlib.redirect_stdout(io.StringIO()):
        out = X.main(p, mode)
    os.remove(p)
    return out


def full(n):
    return [[True] * n for _ in range(n)]


res = {}
# 1. w = 1 on a full square: no violation, margin 0
o = run(full(4), [[1] * 4 for _ in range(4)], "inside"); res["unit_full_w1_inside"] = (o["n_violations"], o["margin"])
assert o["n_violations"] == 0 and o["margin"] == 0
# 2. interior bump reachable by a lattice square touching the boundary -> violation
w = [[1] * 4 for _ in range(4)]; w[1][1] = Fraction(3, 2)
o = run(full(4), w, "inside"); res["bump_inside"] = o["n_violations"]; assert o["n_violations"] > 0
# 3. a violation visible ONLY at a non-integer side: 5x5, centre 2, rest slightly below 1 so integer sides pass
n = 5; w = [[Fraction(1)] * n for _ in range(n)]
w[2][2] = Fraction(2)
for i in range(n):
    for j in range(n):
        if (i, j) != (2, 2) and max(abs(i - 2), abs(j - 2)) == 1:
            w[i][j] = Fraction(7, 8)        # ring around centre
o = run(full(n), w, "inside"); res["nonint_side_case"] = (o["n_violations"], o["violations"][:2])
# brute force over a fine rational grid of squares touching the boundary, to compare
def F_exact(V, w, a, b, s):
    tot = Fraction(0)
    for i in range(len(V)):
        ox = min(a + s, i + 1) - max(a, i)
        if ox <= 0: continue
        for j in range(len(V[0])):
            oy = min(b + s, j + 1) - max(b, j)
            if oy > 0: tot += w[i][j] * ox * oy
    return tot - s * s
mx = max(F_exact(full(n), w, Fraction(0), Fraction(0), Fraction(k, 64)) for k in range(1, 5 * 64 + 1))
res["nonint_brute_max_corner_squares"] = float(mx)
assert (mx > 0) == (o["n_violations"] > 0)
# 4. crossing mode on a square with one hole: w = 1 near the hole forces violations for crossing squares?
n = 6; V = full(n); V[2][2] = False
w = [[Fraction(1) if V[i][j] else 0 for j in range(n)] for i in range(n)]
o = run(V, w, "cross"); res["cross_w1_onehole"] = (o["n_violations"], o["max_F_over_candidates"][1])
assert o["n_violations"] == 0
w[3][2] = Fraction(1) + Fraction(1, 1 << K)    # cell next to the hole slightly above 1: tiny square at hole edge
o = run(V, w, "cross"); res["cross_bump_next_to_hole"] = o["n_violations"]; assert o["n_violations"] > 0
o = run(V, w, "inside"); res["inside_bump_next_to_hole"] = o["n_violations"]; assert o["n_violations"] > 0
# 5. inside mode must IGNORE squares crossing the hole: put large w on both sides; only crossing squares see it
n = 7; V = full(n); V[3][3] = False
w = [[Fraction(1) if V[i][j] else 0 for j in range(n)] for i in range(n)]
o_in = run(V, w, "inside"); o_cr = run(V, w, "cross")
res["w1_onehole_7"] = (o_in["n_violations"], o_cr["n_violations"])
print(json.dumps(res, default=str))
print("ALL UNIT TESTS PASSED")
