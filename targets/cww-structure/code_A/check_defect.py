# Curated by Paata Ivanisvili
"""Numerical test (NOT rigorous, 50 digits) of the Bellman inequality for the constructed function on (1,sqrt3).
For points x in the four unit gaps and pairs a = X(x,-tau), b = X(x,tau), X(x,t) = (x+t)/sqrt(1-t^2), the relative defect
     rel(x,tau) = (2B(x) - B(a) - B(b)) / (2 c psi(a,b)),   psi(a,b) = (Phi(a)+Phi(b))/2 - Phi(x),
is computed on a grid of tau and minimised locally.  B on [1,sqrt3): arcs up to level n, bridges between points in the remaining gaps;
B = c Phi beyond sqrt3;  for a < 1 the larger function 1/(1+a^2) is used.  Expected: rel >= 0, and rel = 0 only at the pairs of Theorem A.
Usage: python3 check_defect.py [level] [points per gap] [tau grid]
"""
import sys, time
from arcs import *
from table_values import evalB

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    npt = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    ntau = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    t0 = time.time()
    T = Tree(5)
    for i in range(4): T.refine(Fr(i), Fr(i + 1), n, 16)
    T.gap(Fr(4), Fr(5))
    c = T.c; top = T.arcs[Fr(4)].r
    def B(y):
        if y >= S3: return (c * Phi(y)).mid(), None
        if y < ONE: return (1 / (1 + y * y)).mid(), None
        if y > top: return None, None
        return evalB(T, y)
    def rel(x, tau):
        a = X(x, -tau); b = X(x, tau)
        if a < 0: return None
        va, la = B(a); vb, lb = B(b)
        if va is None or vb is None: return None
        ps = ((Phi(a) + Phi(b)) / 2 - Phi(x)).mid()
        return float((2 * B(x)[0] - va - vb) / (2 * c * abs(ps))), a, b, la, lb
    print("level %d, tree built in %.0f s" % (n, time.time() - t0), flush=True)
    worst = 1e9; zeros = 0; wrong = 0; cnt = 0
    for i in range(4):
        rl = T.arcs[Fr(i)].r; rr = T.arcs[Fr(i + 1)].r; Ti = S3 - T.a[i]
        for k in range(npt):
            if k % 4 == 3:                         # points inside arcs of low level
                s = Fr(i) + Fr([1, 2, 3, 4][(k // 4) % 4], 4); A = T.arcs[s]
                x = (A.q + (A.r - A.q) * arb(k + 1) / (npt + 2)).mid()
            else:
                x = (rl + (rr - rl) * arb(2 * k + 1) / (2 * npt)).mid()
            lab = evalB(T, x)[1]
            taumax = 0.985
            sz = float(Ti)
            grid = [0.012 * sz * (taumax / (0.012 * sz)) ** (j / (ntau - 1.0)) for j in range(ntau)]
            vals = [rel(x, arb(t)) for t in grid]
            loc = []
            for j in range(1, ntau - 1):
                if vals[j] is None: continue
                l = vals[j - 1][0] if vals[j - 1] else 1e9; r = vals[j + 1][0] if vals[j + 1] else 1e9
                if vals[j][0] <= l and vals[j][0] <= r:
                    u, w = grid[j - 1], grid[j + 1]              # golden section
                    for it in range(60):
                        p = u + 0.381966011250105 * (w - u); q = w - 0.381966011250105 * (w - u)
                        fp, fq = rel(x, arb(p)), rel(x, arb(q))
                        if fp is None or fq is None: break
                        if fp[0] < fq[0]: w = q
                        else: u = p
                    v = rel(x, arb((u + w) / 2))
                    if v is not None: loc.append(v)
            cnt += 1
            if not loc: continue
            v = min(loc, key=lambda z: z[0]); worst = min(worst, v[0])
            isarc = not isinstance(lab, tuple); z = abs(v[0]) < 1e-9
            zeros += z
            if z != isarc: wrong += 1
            print("gap %d  x=%.6f  label %-12s  min rel defect %.3e  at a=%.6f [%s], b=%.6f [%s]" % (i, float(x), lab if isarc else "(%s,%s)" % lab, v[0], float(v[1]), v[3] if not isinstance(v[3], tuple) else "gap", float(v[2]), "b>sqrt3" if v[4] is None else (v[4] if not isinstance(v[4], tuple) else "gap")), flush=True)
    print("points %d, smallest relative defect %.2e, points with defect 0 (<1e-9): %d, disagreement with 'x in an arc': %d   (%.0f s)" % (cnt, worst, zeros, wrong, time.time() - t0))

if __name__ == "__main__":
    main()
