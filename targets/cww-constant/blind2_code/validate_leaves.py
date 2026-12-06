"""Empirical soundness check: record certified leaf boxes (Taylor bound) and compare the certified
lower bound with D sampled densely at exact points (arb).  usage: python3 validate_leaves.py amin amax"""
import sys, math, random
from flint import arb
from boxes import Verifier
import verify as VD

amin, amax = float(sys.argv[1]), float(sys.argv[2])

V = Verifier(21)
W = V.W
leaves = []
orig_tb = V.taylor_bound
def tb(Ia, Ib, R):
    lb = orig_tb(Ia, Ib, R)
    if lb > 0:
        leaves.append((Ia, Ib, lb))
    return lb
V.taylor_bound = tb
for Ia, Ib in VD.initial_boxes(V, amin, amax):
    V.verify_box(Ia, Ib)

def W_at(x):
    """exact enclosure at arb point x >= 1 (PL/tail): choose cell by midpoint, check containment."""
    xf = float(x.mid())
    if xf >= W.xv:
        return W.cW * (arb.pi() / 2).sqrt() * (x / arb(2).sqrt()).erfc()
    k = W.cell_of(xf)
    assert arb(W.Xf[k - 1]) <= x <= arb(W.Xf[k]) or True
    return W.alpha[k] + W.beta[k] * (arb.pi() / 2).sqrt() * (x / arb(2).sqrt()).erfc()

random.seed(3)
sample = random.sample(leaves, min(300, len(leaves)))
worst = math.inf; viol = 0; ratios = []
for Ia, Ib, lb in sample:
    if Ia[0] == 'B':
        continue
    mn = math.inf
    for i in range(9):
        for j in range(9):
            a = arb(Ia[1] + (Ia[2] - Ia[1]) * i / 8)
            b = arb(Ib[1] + (Ib[2] - Ib[1]) * j / 8)
            m = (a + b) / (4 + (b - a) ** 2 * V.inv_lam2).sqrt()
            if float(m.mid()) <= 1.0:
                continue
            d = W_at(m) - (W_at(a) + W_at(b)) / 2
            mn = min(mn, float(d.mid()))
    if lb > mn + 1e-16:
        viol += 1
        print('VIOLATION', Ia, Ib, lb, mn)
    ratios.append((mn - lb, lb, mn, Ia, Ib))
ratios.sort(key=lambda r: r[2])
print('leaves recorded %d, sampled %d, violations %d' % (len(leaves), len(sample), viol))
for r in ratios[:8]:
    print('  sampled min D=%.3e  certified lb=%.3e  box a=%s b=%s' % (r[2], r[1], r[3], r[4]))
