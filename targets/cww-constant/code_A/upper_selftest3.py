"""Check the verifier's Hessian enclosures against mpmath second derivatives (point boxes)."""
import numpy as np, mpmath as mp, types
import upper_verify as UV
from flint import arb
mp.mp.dps = 40
X, V = UV.prepare_W('lr_u3200.npz'); W = UV.Wfun(X, V, 14, 16)
src = open('upper_verify.py').read()
# extract Hessian part by monkeypatching: evaluate taylor on a degenerate box and with huge radius in one direction
eps = mp.mpf(1) / (1 - mp.mpf(2) ** -16) ** 2 - 1
Phi = lambda z: mp.sqrt(mp.pi / 2) * mp.erfc(z / mp.sqrt(2))
rng = np.random.default_rng(5)
bad = 0
for it in range(100):
    y = rng.uniform(1.0, 1.73); t = rng.uniform(0.02, 0.9)
    rg = W.ranges(y, y, t, t)
    lines = (W.lower_line(rg[0], rg[1]), W.upper_line(rg[2], rg[3]), W.upper_line(rg[4], rg[5]))
    L = [(mp.mpf(float(l[0].mid())), mp.mpf(float(l[1].mid()))) for l in lines]
    def g(yy, tt):
        m = yy / mp.sqrt(1 + eps * tt * tt); a = (yy - tt) / mp.sqrt(1 - tt * tt); b = (yy + tt) / mp.sqrt(1 - tt * tt)
        return L[0][0] * Phi(m) + L[0][1] - (L[1][0] * Phi(a) + L[1][1] + L[2][0] * Phi(b) + L[2][1]) / 2
    yy, tt = mp.mpf(y), mp.mpf(t)
    gy = mp.diff(lambda u: g(u, tt), yy); gt = mp.diff(lambda u: g(yy, u), tt)
    gyy = mp.diff(lambda u: g(u, tt), yy, 2); gtt = mp.diff(lambda u: g(yy, u), tt, 2)
    gyt = mp.diff(lambda u: mp.diff(lambda v: g(u, v), tt), yy)
    # box of radius r around (y,t): verifier cy = |gy| r + |Hyy| r^2/2 + |Hyt| r^2/2, ct = |gt| r + |Htt| r^2/2 + |Hyt| r^2/2
    for r in [1e-3, 1e-4]:
        lb, cy, ct = W.taylor(lines, y - r, y + r, t - r, t + r)
        cy_true_lo = float(abs(gy) * r + abs(gyy) * r * r / 2 + abs(gyt) * r * r / 2)
        ct_true_lo = float(abs(gt) * r + abs(gtt) * r * r / 2 + abs(gyt) * r * r / 2)
        # verifier uses box-wide sup of |H| (>= point value) and exact center gradient: must be >= the point version
        if cy < cy_true_lo * (1 - 1e-6) - 1e-18 or ct < ct_true_lo * (1 - 1e-6) - 1e-18:
            bad += 1; print('HESSIAN TOO SMALL', y, t, r, cy, cy_true_lo, ct, ct_true_lo)
        # and not absurdly larger (formula sanity): box sup vs point value differ by O(r)
        if cy > 1.5 * cy_true_lo + 1e-15 or ct > 1.5 * ct_true_lo + 1e-15:
            print('note: large overestimate', y, t, r, cy / cy_true_lo, ct / ct_true_lo)
print('hessian checks done, bad =', bad)
