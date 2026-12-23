# Curated by Paata Ivanisvili
# Audit E, check of Lemma 5.1 in the disc B_R: u_t=(1-t)u_0+t u_1 with two independent random plane waves.
# All interior events (u_t=0, grad u_t=0) and boundary events (u_t=0, d_s u_t=0) with 0<t<1 are found by Newton's method.
# N(u_t) (closed components in the open disc) is measured on a triangulated grid between consecutive events.
# Every jump is compared with the rule of the lemma: extremum +-1; saddle with a loop inside the disc: +1 if (sign of the
# sector bounded by the loop)*(critical value) goes from + to -, else -1; saddle without a loop: 0; boundary event: 0 if the
# touching arc lies outside or its component leaves the disc, otherwise +1 (ends joined) or -1 (closed component cut).
# So every j is predicted, and N(u_1)-N(u_0)=sum of the predicted j is tested for every path.
import sys, time
import numpy as np
from scipy.ndimage import label
seed0, npaths = int(sys.argv[1]), int(sys.argv[2])
R, h, NW = 14.0, 0.05, 40
g1 = np.arange(-R - h, R + 1.5 * h, h); X, Y = np.meshgrid(g1, g1); G = np.c_[X.ravel(), Y.ravel()]
rad = np.hypot(X, Y); disc = rad < R; rim = disc & (rad >= R - 1.5 * h)
S6 = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])

class F:
    def __init__(s, rng):
        a = rng.uniform(0, 2 * np.pi, NW); s.xi = np.c_[np.cos(a), np.sin(a)]; s.a, s.b = rng.normal(size=(2, NW)) / np.sqrt(NW)
    def ev(s, y, order=2):
        ph = y @ s.xi.T; c, si = np.cos(ph), np.sin(ph); f = c @ s.a + si @ s.b
        if order == 0: return f
        g = (c * s.b - si * s.a) @ s.xi
        if order == 1: return f, g
        e = -(c * s.a + si * s.b)
        return f, g, np.stack([e @ s.xi[:, 0]**2, e @ (s.xi[:, 0] * s.xi[:, 1]), e @ s.xi[:, 1]**2], -1)

def closed(v):
    tot = 0
    for s in (1, -1):
        lab, k = label((s * v > 0) & disc, structure=S6); tot += k - len(set(np.unique(lab[rim])) - {0})
    return tot
def uniq(Z, tol=1e-4):
    out = []
    for z in Z:
        if not any(np.abs(z - q).max() < tol for q in out): out.append(z)
    return np.array(out).reshape(-1, Z.shape[1])

def interior_events(u0, u1):
    s = np.arange(-R - .5, R + 1, .45); y = np.stack(np.meshgrid(s, s), -1).reshape(-1, 2); y = y[np.hypot(*y.T) < R + .5]
    f0, f1 = u0.ev(y, 0), u1.ev(y, 0); t = np.clip(-f0 / (f1 - f0), -.3, 1.3)
    for _ in range(40):
        a, b = u0.ev(y), u1.ev(y); f, g, H = [(1 - (t if q.ndim == 1 else t[:, None])) * q + (t if q.ndim == 1 else t[:, None]) * r for q, r in zip(a, b)]
        M = np.zeros((len(y), 3, 3)); M[:, 0, 0] = b[0] - a[0]; M[:, 0, 1:] = g; M[:, 1:, 0] = b[1] - a[1]
        M[:, 1, 1], M[:, 1, 2], M[:, 2, 1], M[:, 2, 2] = H[:, 0], H[:, 1], H[:, 1], H[:, 2]
        M += 1e-12 * np.eye(3); st = np.linalg.solve(M, np.c_[f, g][:, :, None])[:, :, 0]
        st *= np.minimum(1, .25 / np.maximum(np.abs(st).max(1), 1e-30))[:, None]; t = t - st[:, 0]; y = y - st[:, 1:]
    ok = (np.abs(st).max(1) < 1e-9) & (t > 0) & (t < 1) & (np.hypot(*y.T) < R)
    return uniq(np.c_[t, y][ok])
def boundary_events(u0, u1):
    m = 4000; p = 2 * np.pi * np.arange(m) / m
    def W(p):
        y = R * np.c_[np.cos(p), np.sin(p)]; T = np.c_[-np.sin(p), np.cos(p)]
        f0, g0 = u0.ev(y, 1); f1, g1_ = u1.ev(y, 1); d0, d1 = (g0 * T).sum(1), (g1_ * T).sum(1)
        return f0 * (d1 - d0) - d0 * (f1 - f0), f0, f1
    w, _, _ = W(p); i = np.flatnonzero(w * np.roll(w, -1) < 0); a, b = p[i], p[i] + 2 * np.pi / m; wa = w[i]
    for _ in range(45):
        c = (a + b) / 2; wc = W(c)[0]; l = wa * wc > 0; a, b = np.where(l, c, a), np.where(l, b, c)
    _, f0, f1 = W(a); t = -f0 / (f1 - f0); ok = (t > 0) & (t < 1)
    return np.c_[t, R * np.cos(a), R * np.sin(a)][ok]

def loop_sign(ut, p, H):
    """trace the zero set of ut from the saddle p; returns the sign of the sector bounded by a loop inside B_R, or 0"""
    lam, V = np.linalg.eigh(np.array([[H[0], H[1]], [H[1], H[2]]]))           # lam[0]<0<lam[1]
    sl = np.sqrt(-lam[0] / lam[1]); dirs = np.array([V[:, 0] * s1 + sl * V[:, 1] * s2 for s1, s2 in ((1, 1), (-1, 1), (-1, -1), (1, -1))])
    dirs /= np.hypot(*dirs.T)[:, None]; r0 = .08; y = p + r0 * dirs; alive = np.ones(4, bool); hit = -np.ones(4, int)
    f, g = ut(y); y = y - (f / (g**2).sum(1))[:, None] * g; f, g = ut(y)
    T = np.c_[-g[:, 1], g[:, 0]]; sg = np.sign((T * dirs).sum(1)); st = .025
    for k in range(6000):
        f, g = ut(y); T = sg[:, None] * np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
        f, g = ut(y + st / 2 * T); T = sg[:, None] * np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
        y = np.where(alive[:, None], y + st * T, y); f, g = ut(y); y = np.where(alive[:, None], y - (f / (g**2).sum(1))[:, None] * g, y)
        alive &= np.hypot(*y.T) < R
        for i in np.flatnonzero(alive & (np.hypot(*(y - p).T) < r0 * 1.2)):
            if k > 12: hit[i] = int(np.argmax(dirs @ (y[i] - p))); alive[i] = False
        if not alive.any(): break
    for i in range(4):
        j = hit[i]
        if j >= 0:
            if (i - j) % 4 == 2: return 'opposite'
            m = dirs[i] + dirs[j]; q = m @ np.array([[H[0], H[1]], [H[1], H[2]]]) @ m
            return int(np.sign(q))
    return 0

def boundary_rule(ut, p, dc):
    n = p / np.hypot(*p); T0 = np.array([-n[1], n[0]]); e = 1e-3
    def circ(a): return R * np.array([[n[0] * np.cos(a) - n[1] * np.sin(a), n[1] * np.cos(a) + n[0] * np.sin(a)]])
    sb = np.sign(ut(circ(e))[0][0] + ut(circ(-e))[0][0] - 2 * ut(circ(0.0))[0][0]); gam = (ut(p[None])[1] @ n)[0]
    if sb * gam < 0: return 0
    y = p[None].copy(); st = .025; f, g = ut(y); sg = np.sign(np.array([-g[0, 1], g[0, 0]]) @ T0)
    for k in range(8000):
        f, g = ut(y); T = sg * np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
        f, g = ut(y + st / 2 * T); T = sg * np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
        y = y + st * T; f, g = ut(y); y = y - (f / (g**2).sum(1))[:, None] * g
        if k > 12 and np.hypot(*(y[0] - p)) < 1.2 * st: return int(np.sign(dc * sb))
        if np.hypot(*y[0]) > R + 1e-4: return 0
    return 0

tot = dict(ext=0, saddle_loop=0, saddle_free=0, bdry_zero=0, bdry_nonzero=0, single=0, grouped=0, wrong=0, paths=0, sumcheck=0); t0 = time.time()
for sd in range(seed0, seed0 + npaths):
    rng = np.random.default_rng(1000 + sd); u0, u1 = F(rng), F(rng)
    A = u0.ev(G, 0).reshape(X.shape); B = u1.ev(G, 0).reshape(X.shape)
    E = [(e[0], 'i', e[1:]) for e in interior_events(u0, u1)] + [(e[0], 'b', e[1:]) for e in boundary_events(u0, u1)]; E.sort(key=lambda e: e[0])
    # groups of events that the grid cannot separate in time (critical value change below eps between them)
    eps = 0.0025; times = [0.0]; groups = []
    def rate(e): return abs(u1.ev(e[2][None], 0)[0] - u0.ev(e[2][None], 0)[0])
    cur = []; last = 0.0
    for e in E:
        # a boundary event is visible on the grid only when the arc is further than the rim width from the circle
        gr_ = (1 - e[0]) * u0.ev(e[2][None], 1)[1] + e[0] * u1.ev(e[2][None], 1)[1]
        w = (eps if e[1] == 'i' else eps + 2.2 * h * np.hypot(*gr_[0])) / max(rate(e), 1e-9)
        if cur and e[0] - w > last: times.append((last + e[0] - w) / 2); groups.append(cur); cur = []
        elif not cur and e[0] - w <= 0: pass
        cur.append(e); last = max(last, e[0] + w)
    if cur: groups.append(cur)
    times.append(1.0); Ns = [closed((1 - t) * A + t * B) for t in times]; total = 0
    for k, gr in enumerate(groups):
        j = Ns[k + 1] - Ns[k]; prs = []
        for t, kind, p in gr:
            a, b = u0.ev(p[None]), u1.ev(p[None]); H = ((1 - t) * a[2] + t * b[2])[0]; det = H[0] * H[2] - H[1]**2; dc = b[0][0] - a[0][0]
            ut = lambda y, t=t: tuple((1 - t) * q + t * r for q, r in zip(u0.ev(y, 1), u1.ev(y, 1)))
            if kind == 'b': pr = boundary_rule(ut, p, dc); key = 'bdry_nonzero' if pr else 'bdry_zero'
            elif det > 0: pr = int(np.sign(-dc * (H[0] + H[2]))); key = 'ext'
            else:
                q = loop_sign(ut, p, H)
                if q == 'opposite': print('  opposite branches', sd); tot['wrong'] += 1; q = 0
                pr = 0 if q == 0 else int(-np.sign(q * dc)); key = 'saddle_loop' if q else 'saddle_free'
            tot[key] = tot.get(key, 0) + 1; prs.append(pr)
        total += sum(prs)
        tot['single' if len(gr) == 1 else 'grouped'] = tot.get('single' if len(gr) == 1 else 'grouped', 0) + len(gr)
        if sum(prs) != j: tot['wrong'] += 1; print(f'  mismatch seed {sd} near t={gr[0][0]:.4f} p={gr[0][2].round(3)} predicted {prs} measured {j}')
    tot['paths'] += 1; tot['sumcheck'] += (Ns[-1] - Ns[0] == total); tot['absjump'] = tot.get('absjump', 0) + abs(Ns[-1] - Ns[0])
    print(f'seed {sd}: {len(E)} events, N {Ns[0]} -> {Ns[-1]}, sum of predicted j {total}; {time.time()-t0:.0f} s', flush=True)
print(tot)
