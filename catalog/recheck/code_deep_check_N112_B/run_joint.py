# Curated by Paata Ivanisvili
"""Cover of the square {0<=a/n<=r_max, 0<=H_f/a<=1} for one dimension n: every cell is proved by the scalar chain (hi_ind.bound) or by the
joint semidefinite comparison (joint.py, weak duality in ball arithmetic).  Uses the repaired parity constant (REPAIR)."""
import sys, time
import hi_ind
hi_ind.REPAIR = True
from joint import *

EPS = [10, 12, 15, 18, 22, 27]


def cell(J, c, guess):
    s = bound(J.D, *c)
    if s < 1:
        return True, up(s), "scalar", guess
    best = 9.
    if up(s) > 2.2:                       # hopeless without subdivision
        return False, up(s), "scalar", guess
    i0 = EPS.index(guess); tried = {}
    dat = None
    order = [i0]
    while order:
        i = order.pop(0)
        if i in tried or not 0 <= i < len(EPS):
            continue
        P, obj, dat = build(J, *c, EPS[i], dat=dat)
        sol, lr, psd, sizes = solve(P, obj)
        try:
            ub, res = certify(P, obj, sol.z, lr, psd, sizes)
            sc = up(score(ub, c[0]))
        except AssertionError:
            sc = 9.
        tried[i] = sc
        if sc < 1:
            return True, sc, "joint", EPS[i]
        if sc < best:
            best = sc; guess = EPS[i]
            order += [i - 1, i + 1]
        if best > 1.35:
            break
    return False, best, "joint", guess


def run(n, limit=900, log=None):
    t0 = time.time()
    J = JDim(n)
    rm = J.D.rmax
    hs = [Fraction(0), Fraction(1, 2), Fraction(7, 10), Fraction(85, 100), Fraction(95, 100), Fraction(1)]
    rs = [rm * i / 8 for i in range(9)]
    st = [(rs[i], rs[i + 1], hs[j], hs[j + 1], 15) for i in range(8) for j in range(5)]
    cells = {"scalar": 0, "joint": 0}; worst = 0.
    while st:
        a, b, h0, h1, g = st.pop()
        ok, sc, how, g = cell(J, (a, b, h0, h1), g)
        if log:
            print("   [%.4f,%.4f]x[%.4f,%.4f] %s %.4f %s eps %d" % (a, b, h0, h1, ok, sc, how, g), file=log, flush=True)
        if ok:
            cells[how] += 1; worst = max(worst, sc); continue
        if (b - a) < rm / 4000 or sum(cells.values()) + len(st) > limit:
            return n, False, cells, (float(a), float(b), float(h0), float(h1), sc), time.time() - t0
        if (b - a) / rm > (h1 - h0) * Fraction(3, 2):
            m = (a + b) / 2; st += [(a, m, h0, h1, g), (m, b, h0, h1, g)]
        else:
            m = (h0 + h1) / 2; st += [(a, b, h0, m, g), (a, b, m, h1, g)]
    return n, True, cells, worst, time.time() - t0


if __name__ == "__main__":
    for x in sys.argv[1:]:
        n = int(x)
        log = open(os.path.join(os.environ.get("LOGDIR", "."), "joint_%d.log" % n), "w")
        print("n=%d proved=%s cells=%s worst=%s time=%.0fs" % run(n, log=log), flush=True)
