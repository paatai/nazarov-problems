# Curated by Paata Ivanisvili
"""Independent check that the leaves (certificates and empty boxes) cover the whole parameter region of nonball solutions, n=4.
Pure Python Fractions, no libraries.  usage: cover.py certificates.jsonl
Root: k in [6/25,113/200], s in [1,127/100], c in [1,9/5], r_* in [0,1].  It is proved here that the root contains all parameters."""
import sys, json
from fractions import Fraction as F
from math import isqrt
PI_LO, PI_HI = F(3141592653589793, 10 ** 15), F(3141592653589794, 10 ** 15)


def I0(k): return (1 - (1 - k) ** 4) / (4 * k)
def I2(k): return F(1, 3) - F(3, 4) * k + F(3, 5) * k * k - k ** 3 / 6
def J2(k):
    b = (4 * I0(k) - 1) / 3; g = 1 - b
    return b ** 3 / 3 + g * (b * b / 4 + b * g / 10 + g * g / 60)
def sq_lo(q):
    N = 10 ** 30; return F(isqrt(q.numerator * N * N // q.denominator), N)
def sq_hi(q): return sq_lo(q) + F(1, 10 ** 30)
def l_lo(k): return sq_lo(I0(k) / (6 * I2(k)))
def l_hi(k): return sq_hi(I0(k) / (6 * I2(k)))
def H_lo(k): return sq_lo(I0(k) / (6 * J2(k)))
def H_hi(k): return sq_hi(I0(k) / (6 * J2(k)))
def C_lo(k): return 3 * PI_LO / (16 * I0(k))
def C_hi(k): return 3 * PI_HI / (16 * I0(k))


def is_empty(b):
    """no nonball solution with parameters in the box b=(k0,k1,u,v,c0,c1,r0,r1)"""
    k0, k1, u, v, c0, c1, r0, r1 = b
    if u * l_lo(k0) >= 1: return "min rho>=1"
    if H_hi(k1) <= 1: return "H0<=1"
    if r1 < u * l_lo(k0): return "r_* too small"
    lo = max(F(1), C_lo(k0), c0); hi = min(v * C_hi(k1), c1)
    if lo > hi: return "c range"
    return None


ROOT = (F(6, 25), F(113, 200), F(1), F(127, 100), F(1), F(9, 5), F(0), F(1))
assert H_hi(ROOT[0]) < 1 and l_lo(ROOT[1]) > 1                      # k outside of the root is impossible
assert ROOT[3] * l_lo(ROOT[0]) > 1                                  # s >= 1.27 would give min rho > 1
assert ROOT[3] * C_hi(ROOT[1]) < ROOT[5]                            # c <= s C(k) < 1.8

leaves = []; cnt = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        if line.startswith("#"): continue
        c = json.loads(line)
        if c["kind"] == "todo": continue
        rs = c.get("rs") or ["0", "1"]
        b = tuple(F(c[t]) for t in ("k0", "k1", "u", "v", "c0", "c1")) + (F(rs[0]), F(rs[1]))
        if c["kind"] == "ball": assert b[7] == 1
        if c["kind"] == "empty":
            if is_empty(b) is None: print("leaf called empty, not confirmed:", c); continue
        cnt[c["kind"]] = cnt.get(c["kind"], 0) + 1
        leaves.append((c["kind"], b))
print("leaves", cnt)
used = set(); cells = [0, 0]; holes = []


def inside(a, b): return all(b[2 * i] <= a[2 * i] and a[2 * i + 1] <= b[2 * i + 1] for i in range(4))
def meets(a, b): return all(b[2 * i] < a[2 * i + 1] and a[2 * i] < b[2 * i + 1] for i in range(4))


def cov(cell, ls):
    if is_empty(cell): cells[1] += 1; return
    for i in ls:
        if inside(cell, leaves[i][1]): used.add(i); cells[0] += 1; return
    ls = [i for i in ls if meets(cell, leaves[i][1])]
    # choose the face that cuts the cell, preferring the coordinate order k,s,c,r
    for d in range(4):
        cuts = sorted({x for i in ls for x in leaves[i][1][2 * d:2 * d + 2] if cell[2 * d] < x < cell[2 * d + 1]})
        if cuts:
            m = cuts[len(cuts) // 2]
            a = list(cell); a[2 * d + 1] = m; cov(tuple(a), ls)
            a = list(cell); a[2 * d] = m; cov(tuple(a), ls); return
    holes.append(cell)


sys.setrecursionlimit(10000)
cov(ROOT, list(range(len(leaves))))
print("cells: covered by a certificate %d, empty %d, holes %d" % (cells[0], cells[1], len(holes)))
print("certificates used: %d of %d" % (len([i for i in used if leaves[i][0] != "empty"]), len([1 for l in leaves if l[0] != "empty"])))
for h in holes[:60]: print("HOLE", " ".join(str(t) for t in h), "=", [round(float(t), 5) for t in h])
print("COVER COMPLETE" if not holes else "COVER INCOMPLETE")
