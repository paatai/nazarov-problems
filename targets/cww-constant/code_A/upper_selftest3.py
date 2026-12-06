"""Check the verifier's Hessian enclosures (method Wfun.hessian) entrywise against mpmath second derivatives."""
import numpy as np, mpmath as mp
import upper_verify as UV
from flint import arb
mp.mp.dps = 40
X, V = UV.prepare_W('lr_u3200.npz'); W = UV.Wfun(X, V, 14, 16)
eps = mp.mpf(1) / (1 - mp.mpf(2) ** -16) ** 2 - 1
Phi = lambda z: mp.sqrt(mp.pi / 2) * mp.erfc(z / mp.sqrt(2))
rng = np.random.default_rng(5)
worst = 0.0
for it in range(150):
    y = rng.uniform(1.0, 1.73); t = rng.uniform(0.02, 0.95)
    rg = W.ranges(y, y, t, t)
    lines = (W.lower_line(rg[0], rg[1]), W.upper_line(rg[2], rg[3]), W.upper_line(rg[4], rg[5]))
    L = [(mp.mpf(float(l[0].mid())), mp.mpf(float(l[1].mid()))) for l in lines]
    linesx = [(arb(float(l[0].mid())), arb(float(l[1].mid()))) for l in lines]
    def g(yy, tt):
        m = yy / mp.sqrt(1 + eps * tt * tt); a = (yy - tt) / mp.sqrt(1 - tt * tt); b = (yy + tt) / mp.sqrt(1 - tt * tt)
        return L[0][0] * Phi(m) + L[0][1] - (L[1][0] * Phi(a) + L[1][1] + L[2][0] * Phi(b) + L[2][1]) / 2
    yy, tt = mp.mpf(y), mp.mpf(t)
    ref = [mp.diff(lambda u: g(u, tt), yy, 2), mp.diff(lambda u: mp.diff(lambda v: g(u, v), tt), yy),
           mp.diff(lambda u: g(yy, u), tt, 2)]
    H = W.hessian(linesx, arb(y), arb(t))
    for h, r in zip(H, ref):
        if not h.contains(arb(mp.nstr(r, 30))) and abs(float(h.mid()) - float(r)) > 1e-25:
            print('HESSIAN ENTRY MISMATCH', y, t, h, r)
        worst = max(worst, abs(float(h.mid()) - float(r)))
print('max abs diff of Hessian entries vs mpmath:', worst)
