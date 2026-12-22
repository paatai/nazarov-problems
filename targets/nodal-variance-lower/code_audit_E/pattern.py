# Curated by Paata Ivanisvili
# Audit E, check of Lemma 4.1: an explicit function u = w0 + eta*w (finite sum of plane waves |xi|=1),
# its critical points in |y|<=9, the loop, and the sign rule under random C^3-small perturbations.
import numpy as np
from scipy.ndimage import label
rng = np.random.default_rng(5)
L = np.array([(a, b) for a in range(-4, 5) for b in range(-4, 5)
              if (a + b) % 2 == 0 and 0 < np.pi * np.hypot(a, b) <= 11.0]) * np.pi
print('points of L with 0<|z|<=11:', len(L), ' moduli:', sorted(set(np.round(np.hypot(*L.T), 3))))

M = 60
ang = np.pi * (np.arange(M) + 0.5) / M
XI = np.c_[np.cos(ang), np.sin(ang)]

# ---- w: cos and sin of xi.y, conditions w(0)=0, grad w(0)=0, w(z)=-1 on L'
rows = [np.r_[np.ones(M), np.zeros(M)], np.r_[np.zeros(M), XI[:, 0]], np.r_[np.zeros(M), XI[:, 1]]]
rhs = [0.0, 0.0, 0.0]
for z in L:
    rows.append(np.r_[np.cos(XI @ z), np.sin(XI @ z)]); rhs.append(-1.0)
A = np.array(rows); rhs = np.array(rhs)
sv = np.linalg.svd(A, compute_uv=False)
co, *_ = np.linalg.lstsq(A, rhs, rcond=None)
print(f'interpolation matrix {A.shape}: singular values {sv[0]:.3g} .. {sv[-1]:.3g}; residual {np.abs(A@co-rhs).max():.1e}; l1 norm of coefficients {np.abs(co).sum():.2f}')

class Waves:
    """sum a_j cos(xi_j.y)+b_j sin(xi_j.y) with derivatives up to order 2"""
    def __init__(s, xi, a, b): s.xi, s.a, s.b = xi, a, b
    def ev(s, y, order=2):
        ph = y @ s.xi.T; c, si = np.cos(ph), np.sin(ph)
        f = c @ s.a + si @ s.b
        if order == 0: return f
        d = -si * s.a + c * s.b
        g = d @ s.xi
        if order == 1: return f, g
        e = -(c * s.a + si * s.b)
        H = np.stack([e @ s.xi[:, 0]**2, e @ (s.xi[:, 0] * s.xi[:, 1]), e @ s.xi[:, 1]**2], -1)
        return f, g, H
def add(p, q, t=1.0): return Waves(np.r_[p.xi, q.xi], np.r_[p.a, t * q.a], np.r_[p.b, t * q.b])
w0 = Waves(np.array([[1.0, 0], [0, 1.0]]), np.array([-1.0, 1.0]), np.zeros(2))
w = Waves(XI, co[:M], co[M:])

def crit(F, rmax, h=0.2, it=60):
    g1 = np.arange(-rmax - 0.5, rmax + 0.5, h)
    y = np.stack(np.meshgrid(g1, g1), -1).reshape(-1, 2)
    y = y[np.hypot(*y.T) < rmax + 0.5]
    for _ in range(it):
        _, g, H = F.ev(y)
        det = H[:, 0] * H[:, 2] - H[:, 1]**2
        det = np.where(np.abs(det) < 1e-9, 1e-9, det)
        s = np.c_[H[:, 2] * g[:, 0] - H[:, 1] * g[:, 1], -H[:, 1] * g[:, 0] + H[:, 0] * g[:, 1]] / det[:, None]
        n = np.hypot(*s.T); s *= np.minimum(1, 0.3 / np.maximum(n, 1e-30))[:, None]
        y = y - s
    f, g, H = F.ev(y)
    ok = (np.hypot(*g.T) < 1e-10) & (np.hypot(*y.T) <= rmax)
    y = y[ok]; out = []
    for p in y:
        if not any(np.hypot(*(p - q)) < 1e-5 for q in out): out.append(p)
    out = np.array(out); f, g, H = F.ev(out)
    return out, f, H[:, 0] * H[:, 2] - H[:, 1]**2

def trace(F, p, level, start, h=0.01, rmax=9.0):
    """follow {F=level} from p+start until it returns to p (radius 0.05) or leaves |y|<=rmax"""
    y = p + start; pts = [y]
    f, g = F.ev(y[None], 1); y = y - (f[0] - level) * g[0] / (g[0] @ g[0])
    f, g = F.ev(y[None], 1); T = np.array([-g[0, 1], g[0, 0]]); T /= np.hypot(*T)
    sgn = np.sign(T @ start) or 1.0
    ming = np.inf
    for k in range(20000):
        f, g = F.ev(y[None], 1); n = np.hypot(*g[0]); T = sgn * np.array([-g[0, 1], g[0, 0]]) / n
        ym = y + 0.5 * h * T; f, g = F.ev(ym[None], 1); n = np.hypot(*g[0]); T = sgn * np.array([-g[0, 1], g[0, 0]]) / n
        y = y + h * T
        for _ in range(2):
            f, g = F.ev(y[None], 1); y = y - (f[0] - level) * g[0] / (g[0] @ g[0])
        pts.append(y); r = np.hypot(*(y - p))
        if r > 0.3: ming = min(ming, np.hypot(*g[0]))
        if np.hypot(*y) > rmax: return 'leaves', np.array(pts), ming
        if k > 60 and r < 0.05: return 'returns', np.array(pts), ming
    return 'long', np.array(pts), ming

g1 = np.arange(-10, 10.01, 0.1); GG = np.stack(np.meshgrid(g1, g1), -1).reshape(-1, 2); GG = GG[np.hypot(*GG.T) <= 10]
wf, wg = w.ev(GG, 1); supw = np.abs(wf).max()
print(f'sup over |y|<=10: |w|<={supw:.1f}, |grad w|<={np.hypot(*wg.T).max():.1f}  (so the small parameter of the proof is eta*sup|w|)')
print('\n eta (eta*sup|w|) | critical points in |y|<=9, those with |u|<=c3 | values at the critical points near the corners of L | min of |u|+|grad u| on .3<=|y|<=9 | loop')
for eta, c3 in ((0.1, 0.05), (0.3 / supw, 0.15 / supw), (0.1 / supw, 0.05 / supw)):
    u = add(w0, w, eta)
    P, f, det = crit(u, 9.0)
    small = np.abs(f) <= c3
    cor = [i for i in range(len(P)) if 1e-3 < np.min(np.hypot(*(L - P[i]).T)) < 0.5]
    fu, gu = u.ev(GG, 1); r = np.hypot(*GG.T); m = (np.abs(fu) + np.hypot(*gu.T))[(r >= .3) & (r <= 9)].min()
    st, pts, ming = trace(u, np.zeros(2), 0.0, 0.06 * np.array([1, 1.0]) / np.sqrt(2))
    back = pts[-1] / np.hypot(*pts[-1])
    print(f'{eta:.5f} ({eta*supw:.2f})  {len(P)}, {small.sum()} at {np.abs(P[small]).round(6).tolist()} det {det[small].round(3)} | {f[cor].min()/eta:+.3f} eta .. {f[cor].max()/eta:+.3f} eta (n={len(cor)}) | {m:.4f} | {st}, length {0.01*len(pts):.2f}, max|y| {np.hypot(*pts.T).max():.3f}, min|grad| {ming:.4f}, returns along {back.round(3)}')

# ---- sign rule under perturbations: closed components in |y|<9 for v-v(y_v)-s, s=+-small
eta = 0.1; u = add(w0, w, eta)
h = 0.045; g1 = np.arange(-9.0, 9.0 + h / 2, h); X, Y = np.meshgrid(g1, g1); G = np.c_[X.ravel(), Y.ravel()]
disc = (X**2 + Y**2 < 81.0)
S6 = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
rim = disc & ~((np.hypot(X, Y) < 9.0 - 1.6 * h))
def closed(val):
    tot = 0
    for s in (1, -1):
        lab, k = label((s * val > 0) & disc, structure=S6)
        tot += k - len(set(np.unique(lab[rim])) - {0})
    return tot
base = np.concatenate([Waves(u.xi, u.a, u.b).ev(G[i:i + 20000], 0) for i in range(0, len(G), 20000)]).reshape(X.shape)
NT = 10
print('\nperturbations v = u + (random plane wave with sup norm rho on |y|<=9), eta = 0.1')
for rho in (0.005, 0.01):
    ok = 0; shifts = []; quad = []; bad = 0; jumps = []
    for trial in range(NT):
        a = rng.uniform(0, 2 * np.pi, 40); q = Waves(np.c_[np.cos(a), np.sin(a)], rng.normal(size=40), rng.normal(size=40))
        z = np.concatenate([q.ev(G[i:i + 20000], 0) for i in range(0, len(G), 20000)]).reshape(X.shape)
        s = rho / np.abs(z[disc]).max(); v = add(u, q, s)
        P, f, det = crit(v, 9.0, h=0.4, it=40)
        near = np.abs(f) <= 0.3 * eta
        if near.sum() != 1: bad += 1; continue
        yv, fv = P[near][0], f[near][0]; f0, g0 = v.ev(np.zeros((1, 2)), 1)
        shifts.append(np.hypot(*yv)); quad.append(abs(fv - f0[0]) / (g0[0] @ g0[0]))
        val = base + s * z - fv
        eps = 0.004                                   # neck half-width sqrt(2 eps) = 0.09 = 2 h
        jumps.append(closed(val - eps) - closed(val + eps))    # critical value -eps minus critical value +eps
    print(f' rho={rho}: exactly one critical point with |v|<=0.3 eta in {len(jumps)}/{NT} trials; |y_v|<={max(shifts, default=np.nan):.3f}; |v(y_v)-v(0)|/|grad v(0)|^2<={max(quad, default=np.nan):.3f}; count(c<0)-count(c>0) values {sorted(set(jumps))}')
