# Curated by Paata Ivanisvili
"""Repetition of four cells 0<=a/n<=r_max/16 of n=115 (.90<=H_f/a<=.95 and .95<=H_f/a<=1), 116, 117 (.95<=H_f/a<=1) with the final program.  In the first run the constant .020 of D_W was used
there for cutoffs 1.16<A<=1.167, where sec24_DW.py does not prove it.  Now the cutoff is lowered until A<1.16.  Also: check_third of avgtail.py."""
import hi_ind
hi_ind.REPAIR = True
from joint import *
import avgtail
CELLS_ = [(115, 95, 100), (116, 95, 100), (117, 95, 100), (115, 90, 95)]
if len(sys.argv) > 1:                                # python3 close_115_117.py 3 : only the cell with this number
    CELLS_ = [CELLS_[int(sys.argv[1])]]
for k in (10, 12, 14):
    assert avgtail.check_third(k)
print("avgtail.check_third: phi''' >= 0 proved for k=10,12,14", flush=True)
for n, h0, h1 in CELLS_:
    J = JDim(n); c = (Fraction(0), J.D.rmax / 16 + Fraction(1, 10 ** 7), Fraction(h0, 100), Fraction(h1, 100)); best = None
    for e in (10, 12):
        P, obj, dat = build(J, *c, e); sol, lr, psd, sz = solve(P, obj); ub, res = certify(P, obj, sol.z, lr, psd, sz); s = up(score(ub, c[0]))
        best = s if best is None else min(best, s)
        if best < 1:
            break
    print("n=%d a/n in [0,%.5f] H_f/a in [%.2f,%.2f]: score %.4f %s" % (n, float(c[1]), c[2], c[3], best, "PROVED" if best < 1 else "NOT PROVED"), flush=True)
