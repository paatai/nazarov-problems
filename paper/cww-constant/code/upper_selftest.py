"""Independent float cross-checks of upper_verify.py (non-rigorous sanity tests).
 (1) Taylor lower bound <= sampled minimum of the same smooth g on random boxes;
 (2) chosen lines are valid (lower chord <= W on m-range, upper lines >= W on a/b ranges) on samples;
 (3) dense sampling of D(y,tau) with an independent float implementation of W.
usage: python3 upper_selftest.py lower_cert.npz p nbridge"""
import numpy as np, sys
import upper_verify as UV
from scipy.special import erfc
rng = np.random.default_rng(1)
cert, p, nbr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, nbr, p)
lam = 1 - 2.0 ** (-p); eps = lam ** -2 - 1
def Phi(x): return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / np.sqrt(2))
# independent float W
Ab = np.array([float(a.mid()) for a in W.Ab]); vb = np.array([1 - j / 2 ** nbr for j in range(len(Ab))])
tt = np.concatenate([[0.0], Phi(X)[::-1], Phi(Ab)[::-1][1:]])
vv = np.concatenate([[0.0], V[::-1], vb[::-1][1:]])
cWf = V[-1] / Phi(X[-1])
def Wf(z):
    z = np.asarray(z, float); out = np.ones_like(z)
    pz = z > 0
    t = Phi(z[pz])
    out[pz] = np.where(z[pz] >= X[-1], cWf * t, np.interp(t, tt, vv))
    return out
def Dfun(y, t):
    m = y / np.sqrt(1 + eps * t * t); a = (y - t) / np.sqrt(1 - t * t); b = (y + t) / np.sqrt(1 - t * t)
    return Wf(m) - 0.5 * (Wf(a) + Wf(b))
def line_f(l, z):
    return float(l[0].mid()) * Phi(z) + float(l[1].mid())

# (1)+(2)
bad1 = bad2 = 0; ntest = 0
for it in range(3000):
    y0 = rng.uniform(1.0, W.xstar - 1e-3); dy = 10 ** rng.uniform(-5, -2); y1 = min(y0 + dy, W.xstar)
    t0 = rng.uniform(0.01, 0.95); dt = 10 ** rng.uniform(-5, -1.5); t1 = min(t0 + dt, 0.99)
    rg = W.ranges(y0, y1, t0, t1)
    mlo, mhi, alo, ahi, blo, bhi = rg
    lines = (W.lower_line(mlo, mhi), W.upper_line(alo, ahi), W.upper_line(blo, bhi))
    lb, cy, ct = W.taylor(lines, y0, y1, t0, t1)
    ys = np.linspace(y0, y1, 25); ts = np.linspace(t0, t1, 25)
    Y, T = np.meshgrid(ys, ts)
    m = Y / np.sqrt(1 + eps * T * T); a = (Y - T) / np.sqrt(1 - T * T); b = (Y + T) / np.sqrt(1 - T * T)
    g = line_f(lines[0], m) - 0.5 * (line_f(lines[1], a) + line_f(lines[2], b))
    ntest += 1
    if np.isfinite(lb) and lb > g.min() + 1e-13:
        bad1 += 1; print('TAYLOR BOUND EXCEEDS SAMPLED MIN', y0, y1, t0, t1, lb, g.min())
    # line validity
    e1 = line_f(lines[0], m) - Wf(m); e2 = Wf(a) - line_f(lines[1], a); e3 = Wf(b) - line_f(lines[2], b)
    worst = max(e1.max(), e2.max(), e3.max())
    if worst > 1e-12:
        bad2 += 1; print('LINE INVALID', y0, y1, t0, t1, e1.max(), e2.max(), e3.max())
    # range validity
    if m.min() < mlo - 1e-15 or m.max() > mhi + 1e-15 or a.min() < alo - 1e-15 or a.max() > ahi + 1e-15 or \
       b.min() < blo - 1e-15 or b.max() > bhi + 1e-15:
        print('RANGE INVALID', y0, y1, t0, t1)
print('taylor tests', ntest, 'bad taylor', bad1, 'bad lines', bad2)

# (3) dense sampling of D
worst = (np.inf, None)
ys = np.linspace(1.0, W.xstar, 1201)[1:-1]
for y in ys:
    t0 = W.lemma_tau0(y - 1e-9, y + 1e-9)
    ts = np.concatenate([np.linspace(t0, 0.3, 3000), np.linspace(0.3, 0.999, 3000)])
    D = Dfun(np.full_like(ts, y), ts)
    k = np.argmin(D)
    if D[k] < worst[0]:
        worst = (D[k], (y, ts[k]))
print('min sampled D over R1:', worst)
# small tau: Phi-inequality (*) with dilation
mins = np.inf
for y in ys[::10]:
    t0 = W.lemma_tau0(y - 1e-9, y + 1e-9)
    ts = np.linspace(1e-4, t0, 200)
    h = Phi(y / np.sqrt(1 + eps * ts * ts)) - 0.5 * (Phi((y - ts) / np.sqrt(1 - ts * ts)) + Phi((y + ts) / np.sqrt(1 - ts * ts)))
    mins = min(mins, (h / ts ** 2).min())
print('min of h/tau^2 over R0 samples (should be > 0):', mins)
