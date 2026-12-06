"""Finite-difference checks of the Taylor derivative formulas and of the lemma identity h' = y tau e^{-y^2/2} P."""
import numpy as np, mpmath as mp
import upper_verify as UV
from flint import arb
mp.mp.dps = 40
X, V = UV.prepare_W('lr_u3200.npz'); W = UV.Wfun(X, V, 14, 16)
eps = mp.mpf(1) / (1 - mp.mpf(2) ** -16) ** 2 - 1
Phi = lambda z: mp.sqrt(mp.pi / 2) * mp.erfc(z / mp.sqrt(2))
rng = np.random.default_rng(3)
worst = 0
for it in range(200):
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
    # verifier's formulas at a degenerate box -> center values and Hessian at the point
    lb, cy, ct = W.taylor(lines, y, y, t, t)        # zero radius: lb = g
    # recompute internals: use a tiny box and compare cy/ct scaling
    r = 1e-6
    lb2, cy2, ct2 = W.taylor(lines, y - r, y + r, t - r, t + r)
    est = float(abs(gy) * r + abs(gt) * r + (abs(gyy) + 2 * abs(gyt) + abs(gtt)) * r * r / 2)
    worst = max(worst, abs(float(g(yy, tt)) - lb) / max(1e-300, abs(float(g(yy, tt)))) if abs(float(g(yy,tt)))>1e-12 else abs(float(g(yy,tt))-lb))
    if abs((cy2 + ct2) - est) > 1e-3 * est + 1e-18:
        print('MISMATCH derivative terms', y, t, cy2 + ct2, est)
print('max rel diff g(center): verifier vs mpmath', worst)
# lemma identity
for it in range(20):
    y = mp.mpf(rng.uniform(1, 1.73)); t = mp.mpf(rng.uniform(1e-3, 0.1))
    h = lambda tt: Phi(y / mp.sqrt(1 + eps * tt * tt)) - (Phi((y - tt) / mp.sqrt(1 - tt * tt)) + Phi((y + tt) / mp.sqrt(1 - tt * tt))) / 2
    hp = mp.diff(h, t)
    m = y / mp.sqrt(1 + eps * t * t); p = t * t * (1 + y * y) / (2 * (1 - t * t)); q = y * t / (1 - t * t)
    phi = 3 * (q * mp.cosh(q) - mp.sinh(q)) / q ** 3
    P = eps * mp.e ** ((y * y - m * m) / 2) / (1 + eps * t * t) ** 1.5 - mp.e ** (-p) * t * t / (1 - t * t) ** 2.5 * (mp.cosh(q) - y * y * phi / (3 * (1 - t * t) ** 2))
    rel = abs(hp - y * t * mp.e ** (-y * y / 2) * P) / abs(hp)
    if rel > 1e-20:
        print('LEMMA IDENTITY MISMATCH', y, t, rel)
print('lemma identity checked')
