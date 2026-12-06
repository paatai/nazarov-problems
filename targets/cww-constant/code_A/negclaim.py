"""Rigorous check that U = W(lam x) is NOT a supersolution for large p (so a verifier failure there is expected).
At a midpoint x of a PL cell inside J1, the single splitting (1, Y1(x)) with Y1(x) >= sqrt3 gives the rigorous lower bound
    B(x) >= 1/4 + (c_W/2) Phi(Y1(x))      (Bellman inequality, B(1) = 1/2, B = c Phi on [sqrt3, inf), c >= c_W),
while U(x) = W(lam x) <= Wup(lo(lam x)).  If the lower bound exceeds the upper bound, then U(x) < B(x), impossible for a
supersolution (B is the least one).   usage: python3 negclaim.py cert.npz p"""
import sys, numpy as np
from flint import arb
import upper_verify as UV

cert, p = sys.argv[1], int(sys.argv[2])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, 14, p)
best = None
idx = [k for k in range(len(X) - 1) if 1.4054 < X[k] and X[k + 1] < 1.4076]
for k in idx:
    x = 0.5 * (X[k] + X[k + 1])
    xa = arb(x)
    Y1 = ((1 + xa * xa) - 2 * xa * (2 - xa * xa).sqrt()) / (xa * xa - 1)
    assert Y1 > arb(3).sqrt()
    lowB = arb(1) / 4 + W.cW / 2 * UV.Phi(Y1)
    upU = W.Wup(UV.lo(W.lam * xa))
    gap = lowB - upU
    if best is None or float(gap.lower()) > float(best[0].lower()):
        best = (gap, x)
gap, x = best
print('p=%d: best cell midpoint x=%.9f : [lower bound for B(x)] - [upper bound for U(x)] = %s' % (p, x, gap))
print('U is NOT a supersolution (rigorous):', bool(gap > 0))
