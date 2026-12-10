"""Hostile auditor B: consistency check.  For axis-parallel boxes of arbitrary shape the constant-1 covering statement holds
(FPL_1 for boxes), so a crossing certificate for squares with sum > |V| must violate the box condition somewhere.
We look for one-cell-thick rectangles [a,b] x [j,j+1] (or transposed) that are not inside int V_* (they touch the outer
boundary or a hole) and have average of f greater than 1.  Exact rational arithmetic on the shipped text file."""
import sys, json
from fractions import Fraction as Fr
sys.path.insert(0, ".")
import exact_check as X

V, Wint, hdr = X.load(sys.argv[1])
nx, ny = len(V), len(V[0])
DEN = (1 << hdr["K"]) * hdr["T"]; NUM = 1 << hdr["E"]
best = (Fr(-10**9), None)
row_excess = []
for axis in (0, 1):
    for j in range(ny if axis == 0 else nx):
        line = [Wint[i][j] if axis == 0 else Wint[j][i] for i in range(nx if axis == 0 else ny)]
        inV = [V[i][j] if axis == 0 else V[j][i] for i in range(len(line))]
        tot = sum(line) * NUM
        row_excess.append(Fr(tot, DEN) - sum(inV))
        n = len(line)
        P = [0]
        for v in line:
            P.append(P[-1] + v)
        for a in range(n):
            for b in range(a + 1, n + 1):          # cells a..b-1, rectangle [a,b] x [j,j+1]
                if not all(inV[a:b]):
                    continue
                touches = a == 0 or b == n or not inV[a - 1] or not inV[b] if 0 < a and b < n else True
                if not touches:
                    continue
                avg = Fr((P[b] - P[a]) * NUM, DEN * (b - a))
                if avg > best[0]:
                    best = (avg, (axis, j, a, b))
print(json.dumps(dict(max_avg_thin_rect_touching=float(best[0]), arg=best[1],
                      max_line_excess=float(max(row_excess)), n_lines_with_excess=sum(1 for r in row_excess if r > 0))))
