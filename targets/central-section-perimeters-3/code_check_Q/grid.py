# Curated by Paata Ivanisvili
"""Rigorous point values (qpoint.py) on a grid that covers the region Omega of constructor_A4.md (points, not cells:
this is no proof of (Q) on Omega).  usage: python3 grid.py EL rho0 rho1 drho nX  > out"""
import sys, math, time
from flint import arb
import qpoint as Q

EL = arb(sys.argv[1])
r0, r1, dr = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
nX = int(sys.argv[5])
D = Q.HERE + '/..'
ce = Q.read_cert(D + '/code_Q2/certificate_56c.txt')
Ltab = Q.read_L(D + '/code_Q2/lower_target_56.txt')
MST = math.sqrt(math.pi ** 2 / 4 - 1)


def Xmax(r):
    a = r * r / 0.56 ** 2 - 1
    if r < 1:
        return a
    b = math.sqrt(math.pi ** 2 / 4 - r * r)
    rhs = math.pi / 2 * (1 - 1 / b)
    lo, hi = 0.0, math.pi / 2
    for _ in range(80):                      # alpha - sin alpha increasing
        m = (lo + hi) / 2
        if m - math.sin(m) < rhs:
            lo = m
        else:
            hi = m
    be = b * math.cos(lo)
    return min(a, r * r / be ** 2)


t0 = time.time()
best = [(1e9, None)] * 3
n = 0
r = r0
while r <= r1 + 1e-12:
    rr = min(r, MST - 1e-9)
    xm = Xmax(rr)
    # X = 0 only at rho = 1 (there (Q0) is the limit without the term (rho-1)^2/X; for rho != 1 this term tends to infinity)
    Xs = sorted(set([x for x in (1e-3, 5e-3, 0.02) if x < xm] + [xm * (i / nX) for i in range(1, nX + 1) if xm > 0]))
    if abs(rr - 1) < 1e-9:
        Xs = [0.0] + Xs
    for X in Xs:
        if X > xm:
            continue
        q = Q.evaluate(ce, Ltab, arb(repr(rr)), arb(repr(X)), EL=EL)
        n += 1
        lows = [float(q[i].lower()) for i in range(3)]
        for i in range(3):
            if lows[i] < best[i][0]:
                best[i] = (lows[i], (rr, X))
        if min(lows) < 0.004:
            print('  low: rho %.5f X %.5f  %.5f %.5f %.5f' % (rr, X, *lows))
    print('rho %.5f Xmax %.4f  min so far Q0 %.5f at %s  Q1 %.5f at %s  Q2 %.5f at %s  n=%d %.0fs' %
          (rr, xm, best[0][0], best[0][1], best[1][0], best[1][1], best[2][0], best[2][1], n, time.time() - t0))
    sys.stdout.flush()
    r += dr
print('points %d; minima of the rigorous lower bounds: Q0 %.6f %s, Q1 %.6f %s, Q2 %.6f %s' %
      (n, best[0][0], best[0][1], best[1][0], best[1][1], best[2][0], best[2][1]))
