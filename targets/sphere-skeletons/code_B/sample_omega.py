"""Sample the M = 2 part of the chamber, Omega = {c in Ch0 : U_c has a maximum in S_0^in}, through its
parametrisation c = X_w(tau), w in S_0^in, tau_0(w) < tau < tau*(w)  (numerical evidence only)."""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from n3lib import *
from check_fold import config_from_ball

mink = lambda a, b: -a[0] * b[0] + a[1:] @ b[1:]

def Xw(w, tau):
    P = istereo(w); Q = istereo(1 / w ** 2)
    p = np.concatenate([[1.0], P]); q = np.concatenate([[1.0], Q])
    X = (np.exp(-tau) * p + np.exp(tau) * q) / np.sqrt(-2 * mink(p, q))
    return X[1:] / (1 + X[0])

def in_ch0(cb):
    return cb[2] > 0 and 0 < np.arctan2(cb[1], cb[0]) < np.pi / 3

def taustar(w):
    return 0.5 * np.log((1 + abs(w) ** 4) / (2 * abs(w) * (1 + abs(w) ** 2)))

def tau0(w):
    ts = taustar(w); lo = ts - 1
    while in_ch0(Xw(w, lo)):
        lo -= 1
        if lo < ts - 60: return None
    hi = ts
    for it in range(60):
        mid = (lo + hi) / 2
        if in_ch0(Xw(w, mid)): hi = mid
        else: lo = mid
    return hi

def classify(cb, rng):
    M = config_from_ball(cb); Minv = np.linalg.inv(M)
    A = np.array([istereo(mob(M, om ** j)) for j in range(3)])
    cps = crit_points(A, rng)
    dmin = min(np.linalg.norm(A[i] - A[j]) for i in range(3) for j in range(i))
    rtrap = 0.03 * dmin
    res = []
    for x, rp in cps:
        w = mob(Minv, stereo(x)); ang = (np.degrees(np.angle(w)) + 360) % 360
        r = dict(kind='max' if rp < 1 else 'sad', sector=int(ang // 60), inside=bool(abs(w) < 1), rp=rp)
        if r['kind'] == 'sad':
            H, E = shess(x, A); ev, V = np.linalg.eigh(H); v = E @ V[:, 0]
            ends, exits = [], []
            for sg in (1, -1):
                x0 = x * np.cos(1e-7) + sg * v * np.sin(1e-7)
                def f(t, y):
                    g = -sgrad(y, A); n = np.linalg.norm(g)
                    return g / n - y * (y @ (g / n))
                evs = []
                for j in range(3):
                    e = (lambda c: (lambda t, y: np.sum((y - c) ** 2) - rtrap ** 2))(A[j]); e.terminal = True; e.direction = -1; evs.append(e)
                sol = solve_ivp(f, (0, 60), x0, method='DOP853', rtol=1e-10, atol=1e-12, events=evs, dense_output=False, max_step=0.05)
                end = None
                for j, te in enumerate(sol.t_events):
                    if len(te): end = j
                ends.append(end)
                # first sector change along the branch (for s' only)
                W = np.array([mob(Minv, stereo(y)) for y in sol.y.T])
                secs = (np.degrees(np.angle(W)) + 360) % 360 // 60
                ch = [int(s) for k, s in enumerate(secs) if k == 0 or s != secs[k - 1]]
                exits.append(ch[:4])
            r['zeros'] = tuple(sorted(ends)) if None not in ends else None
            r['path'] = exits
        res.append(r)
    return res

if __name__ == '__main__':
    seed = int(sys.argv[1]); n = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    bad = 0; tally = {}
    for it in range(n):
        # w uniform in the sector S_0^in w.r.t. area of the unit disc
        w = np.sqrt(rng.uniform(1e-4, 1)) * np.exp(1j * rng.uniform(0, np.pi / 3))
        t0 = tau0(w)
        if t0 is None: continue
        ts = taustar(w)
        # mix: uniform in tau, plus near-fold and near-wall samples
        u = rng.uniform()
        tau = t0 + (ts - t0) * (u if it % 3 == 0 else (1 - u ** 4 if it % 3 == 1 else u ** 4))
        cb = Xw(w, tau)
        if not in_ch0(cb): continue
        res = classify(cb, rng)
        Mx = sum(r['kind'] == 'max' for r in res)
        sp = [r for r in res if r['kind'] == 'sad' and r['sector'] == 0]
        key = (Mx, tuple(sorted((r['kind'], r['sector'], r['inside'], r.get('zeros')) for r in res)))
        tally[key] = tally.get(key, 0) + 1
        if Mx != 2 or not sp or sp[0].get('zeros') != (0, 1):
            bad += 1
            print('NON-THETA?', w, tau, t0, ts, res)
        elif it < 60 or it % 50 == 0:
            print(it, 'w=%.3f@%.1f' % (abs(w), np.degrees(np.angle(w))), 'frac=%.4f' % ((tau - t0) / (ts - t0)), "s' paths:", sp[0]['path'], flush=True)
    for k, v in tally.items(): print(v, k)
    print('bad', bad)
