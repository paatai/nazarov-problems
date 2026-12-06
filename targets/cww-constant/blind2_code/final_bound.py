"""Rigorous evaluation (arb) of the upper bound  c <= c_W Phi(lam sqrt3) / Phi(sqrt3),  lam = 1 - 2^-p,
valid once U = W(lam .) is certified to be a supersolution (needs lam sqrt3 >= x_v)."""
import sys
from flint import arb, ctx
from wmodel import WModel, Phi, SQRT3

ctx.prec = 200
Wm = WModel(verbose=False)
cW = arb(float(Wm.V[-1])) / Phi(arb(Wm.xv))
TARGET = arb('1.286114748407')
for p in [int(s) for s in sys.argv[1:]] or [21]:
    lam = 1 - arb(2) ** (-p)
    ok_xv = lam * SQRT3 >= arb(Wm.xv)
    bound = cW * Phi(lam * SQRT3) / Phi(SQRT3)
    print('p=%d: lam*sqrt3 - x_v = %s (>0: %s)' % (p, (lam * SQRT3 - arb(Wm.xv)).str(8), ok_xv))
    print('      c_W = %s' % cW.str(22))
    print('      c_W Phi(lam sqrt3)/Phi(sqrt3) = %s' % bound.str(22))
    print('      <= 1.286114748407 certified: %s   (slack %s)' % (bound < TARGET, (TARGET - bound).str(5)))
