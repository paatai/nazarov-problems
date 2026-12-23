# Curated by Paata Ivanisvili
# For every surviving system of enum (angle equations + forced relations between the sides) decide whether a polygon with these angles
# satisfies the forced relations.  Angles: exact solution of the printed equations; side vectors: closing equations (50 digits).
import re, sys, itertools
import mpmath as mp
import sympy as sp
mp.mp.dps = 50
bad = tot = 0
for fn in sys.argv[1:]:
    K = n = None
    for line in open(fn):
        m = re.match(r"k=(\d) n=(\d+)", line)
        if m:
            K, n = int(m[1]), int(m[2])
            continue
        m = re.match(r"\s+(\d+) x angles:(.*?)sides:(.*)", line)
        if not m or n in (3, 4):
            continue
        tot += 1
        a = sp.symbols("a1:%d" % (K + 1))
        eq = [sum(a) - 180 * (K - 2)] + [sum(int(c) * x for c, x in zip(v.split(","), a)) - int(t) for v, t in re.findall(r"\(([\d,]+)\)=(\d+)", m[2])]
        sol = sp.linsolve(eq, a)
        s = list(sol)[0]
        assert not any(x.free_symbols for x in s), "angles not determined: " + line
        ang = [mp.mpf(sp.Rational(x).p) / sp.Rational(x).q for x in s]
        d, D = [mp.mpf(0)], mp.pi / 180
        for x in ang[1:]:
            d.append(d[-1] + 180 - x)
        rows = [[mp.cos(x * D) for x in d], [mp.sin(x * D) for x in d]]
        for i, j, c in [(i, j, c) for i, c, j in re.findall(r"s(\d)=(\d?)s(\d)(?!\+)(?=\s|$)", m[3])]:
            r = [mp.mpf(0)] * K
            r[int(i) - 1] += 1
            r[int(j) - 1] -= int(c or 1)
            rows.append(r)
        for i, j, l in re.findall(r"s(\d)=s(\d)\+s(\d)", m[3]):
            r = [mp.mpf(0)] * K
            r[int(i) - 1] += 1
            r[int(j) - 1] -= 1
            r[int(l) - 1] -= 1
            rows.append(r)
        # positive solution of rows * s = 0 ?  the rank is full iff only s = 0
        M = mp.matrix(rows)
        sv = mp.svd_r(M, compute_uv=False)
        full = min(sv) > mp.mpf(10) ** -20 if len(rows) >= K else False
        if not full:
            bad += 1
            print("POSSIBLE:", line.strip(), [str(x) for x in s])
print("systems tested (n = 5, 7):", tot, " with a possible polygon:", bad)
