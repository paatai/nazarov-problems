"""Float cross-check of the min-of-lines lower bound (Wfun.lower_lines) and of the Taylor bound with those lines:
 (1) for random ranges [zlo,zhi] (many straddling PL/bridge nodes, the junctions x=1 and x=xv):
     min_j l_j(Phi(z)) <= W(z) at sampled z, with W from an independent float implementation;
 (2) for random boxes whose m-range straddles nodes: Taylor lower bound with each line <= sampled minimum of the
     corresponding smooth g.
usage: python3 upper_selftest4.py lower_cert.npz p nbridge"""
import numpy as np, sys
import upper_verify as UV
from scipy.special import erfc
rng = np.random.default_rng(7)
cert, p, nbr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, nbr, p)
lam = 1 - 2.0 ** (-p); eps = lam ** -2 - 1
def Phi(x): return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / np.sqrt(2))
Ab = np.array([float(a.mid()) for a in W.Ab]); vb = np.array([1 - j / 2 ** nbr for j in range(len(Ab))])
tt = np.concatenate([[0.0], Phi(X)[::-1], Phi(Ab)[::-1][1:]])
vv = np.concatenate([[0.0], V[::-1], vb[::-1][1:]])
cWf = V[-1] / Phi(X[-1])
def Wf(z):
    z = np.asarray(z, float); out = np.ones_like(z); pz = z > 0; t = Phi(z[pz])
    out[pz] = np.where(z[pz] >= X[-1], cWf * t, np.interp(t, tt, vv)); return out
def line_f(l, z):
    return float(l[0].mid()) * Phi(z) + float(l[1].mid())

bad = 0; nl = 0; none = 0
centers = np.concatenate([X[rng.integers(0, len(X), 1500)], Ab[rng.integers(1, len(Ab), 500)],
                          np.full(200, 1.0), np.full(200, X[-1])])
for c in centers:
    r = 10 ** rng.uniform(-9, -3)
    zlo, zhi = max(c - r * rng.uniform(0, 1), 1e-6), c + r * rng.uniform(0, 1)
    lls = W.lower_lines(zlo, zhi)
    if lls is None:
        none += 1; continue
    nl += 1
    z = np.linspace(zlo, zhi, 200)
    mn = np.min([line_f(l, z) for l in lls], axis=0)
    e = (mn - Wf(z)).max()
    if e > 1e-12:
        bad += 1; print('MIN-OF-LINES EXCEEDS W', zlo, zhi, e)
print('min-of-lines tests', nl, '(skipped, > cap:', none, ') failures', bad)

bad2 = 0; nt = 0
for it in range(1500):
    node = X[rng.integers(1, len(X) - 1)]
    t0 = rng.uniform(0.001, 0.7); dt = 10 ** rng.uniform(-7, -3); t1 = min(t0 + dt, 0.99)
    y0 = node * np.sqrt(1 + eps * t0 * t0) - 10 ** rng.uniform(-9, -5); y1 = y0 + 10 ** rng.uniform(-8, -4)
    if not (1.0 < y0 < y1 < W.xstar):
        continue
    mlo, mhi, alo, ahi, blo, bhi = W.ranges(y0, y1, t0, t1)
    lls = W.lower_lines(mlo, mhi)
    if lls is None:
        continue
    upA, upB = W.upper_line(alo, ahi), W.upper_line(blo, bhi)
    Y, T = np.meshgrid(np.linspace(y0, y1, 21), np.linspace(t0, t1, 21))
    m = Y / np.sqrt(1 + eps * T * T); a = (Y - T) / np.sqrt(1 - T * T); b = (Y + T) / np.sqrt(1 - T * T)
    for ll in lls:
        lb = W.taylor((ll, upA, upB), y0, y1, t0, t1)[0]
        g = line_f(ll, m) - 0.5 * (line_f(upA, a) + line_f(upB, b))
        nt += 1
        if np.isfinite(lb) and lb > g.min() + 1e-13:
            bad2 += 1; print('TAYLOR BOUND EXCEEDS SAMPLED MIN', y0, y1, t0, t1, lb, g.min())
print('taylor-with-each-line tests', nt, 'failures', bad2)
