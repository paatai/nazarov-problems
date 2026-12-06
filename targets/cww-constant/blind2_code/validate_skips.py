"""Independent pointwise check of the skip rules and of the range enclosures used by boxes.py.

usage: python3 validate_skips.py P STRIDE NSAMP
Runs the DFS on every STRIDE-th initial box with recording on; for each skipped sub-box, samples
NSAMP random exact points (a,b) of the box (a in the true bridge cell for bridge intervals) and checks
with arb that y, m, tau lie in the recorded ranges and that the recorded skip reason holds at the
point; for 'tau<=tau0' it also checks F(y,tau) >= 0 (the Phi-comparison quantity of Lemma S).
"""
import sys, random, math
from flint import arb, ctx
from boxes import Verifier
from wmodel import Phi
import verify as VD

ctx.prec = 128
p = int(sys.argv[1]) if len(sys.argv) > 1 else 21
STRIDE = int(sys.argv[2]) if len(sys.argv) > 2 else 50
NS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
random.seed(12345)

V = Verifier(p)
V.record = []
boxes = VD.initial_boxes(V)
for (Ia, Ib) in boxes[::STRIDE]:
    V.verify_box(Ia, Ib)
print('p=%d: initial boxes run %d, skipped sub-boxes recorded %d' % (p, len(boxes[::STRIDE]), len(V.record)))


def true_bounds(I):
    if I[0] == 'B':
        return V.br.A(I[1], I[2]), V.br.A(I[1] + 1, I[2])
    return arb(I[1]), arb(I[2])


def sample(I):
    lo, hi = true_bounds(I)
    u = random.random()
    x = lo + (hi - lo) * arb(u)
    return arb(x.mid())          # exact point; may leave the true cell by < 1e-38 at the ends


counts = {}
bad = []
for (_, Ia, Ib, R) in V.record:
    why = R['why']
    counts[why] = counts.get(why, 0) + 1
    for _ in range(NS):
        a, b = sample(Ia), sample(Ib)
        if b < a:
            continue                 # points with b < a are covered by their mirror images (a<->b)
        d = b - a
        y = (a + b) / (4 + d * d).sqrt()
        m = (a + b) / (4 + d * d * V.inv_lam2).sqrt()
        tau = abs(d) / (4 + d * d).sqrt()
        ok_rng = (y.lower() >= R['y'][0] and y.upper() <= R['y'][1] and m.lower() >= R['m'][0]
                  and m.upper() <= R['m'][1] and tau.upper() <= R['tau'][1]
                  and tau.lower() >= R['tau'][0])
        if why == 'b<=a':
            ok = b <= a
        elif why == 'y<=1':
            ok = y <= 1
        elif why == 'y>=sqrt3':
            ok = y >= arb(3).sqrt()
        elif why == 'm<=1':
            ok = m <= 1
        elif why == 'a>=m':
            ok = a >= m
        else:
            ok = tau <= R['tau0']
            if ok and b > a and 1 <= y <= arb(3).sqrt():
                F = Phi(m) - (Phi(a) + Phi(b)) / 2
                ok = F >= 0
                if not ok:
                    print('F check failed', a, b, F)
        if not (ok and ok_rng):
            bad.append((why, float(a.mid()), float(b.mid()), ok, ok_rng))
print('skip reasons:', counts)
print('points checked: %d, violations: %d' % (NS * len(V.record), len(bad)))
for x in bad[:20]:
    print('  VIOLATION', x)
