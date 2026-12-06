"""Outward-rounded decimal table of the enclosures  W(x) <= B(x) <= W(lam x),  lam = 1 - 2^-p,  at sample points x
(x = the binary64 number nearest to the decimal shown).  Lower bounds (Theorem A) are rounded down, upper bounds
(Theorem C; valid once upper_verify.py has VERIFIED this p) are rounded up.
usage: python3 enclosure_table.py rf2f.npz 21"""
import sys
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING
from flint import arb
import upper_verify as UV

cert, p = sys.argv[1], int(sys.argv[2])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, 14, p)


def dec(f, nd, mode):
    return str(Decimal(f).quantize(Decimal(1).scaleb(-nd), rounding=mode))


print('p = %d;  columns: x, lower bound W(x), upper bound W(lam x), lower and upper bounds for B(x)/Phi(x)' % p)
for s in ['1.00', '1.05', '1.10', '1.15', '1.20', '1.25', '1.30', '1.35', '1.40', '1.45', '1.50', '1.55', '1.60',
          '1.65', '1.70', '1.73']:
    x = float(s)
    T = UV.Phi(arb(x))
    L = W.Wlow(x)
    U = W.Wup(UV.lo(W.lam * arb(x)))
    print(s, dec(UV.lo(L), 10, ROUND_FLOOR), dec(UV.hi(U), 10, ROUND_CEILING),
          dec(UV.lo(L / T), 8, ROUND_FLOOR), dec(UV.hi(U / T), 8, ROUND_CEILING))
