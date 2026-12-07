"""Exploration (numerical evidence only): for random configurations of 3 points, normalise the labels so that the
parameter c lies in the chamber Ch0, and record the sector/side of every critical point and the zero graph."""
import sys, itertools, json
import numpy as np
from scipy.integrate import solve_ivp
from n3lib import *

def normalise(A):
    for perm in itertools.permutations(range(3)):
        for mir in (0, 1):
            B = A[list(perm)].copy()
            if mir:
                B[:, 1] *= -1
            al = [stereo(b) for b in B]
            if any(not np.isfinite(abs(x)) for x in al):
                continue
            M = mob_from3(al, [1, om, om ** 2])
            P = lambda w: istereo(mob(M, w))
            nC, dC = circle_plane(B)
            ok = (nC @ P(0) > dC)
            for k, test in ((0, -1j), (2, np.exp(1j * np.pi * 150 / 180)), (1, np.exp(1j * np.pi * 210 / 180))):
                n, d = circle_plane([P(om ** k), P(0), P(np.inf)])
                ok = ok and (n @ P(test) > d)
            if ok:
                return perm, mir, M, B
    return None

def desc_end(x0, A, rtrap):
    def f(t, x):
        g = -sgrad(x, A); n = np.linalg.norm(g)
        return g / n - x * (x @ (g / n))
    evs = []
    for j in range(3):
        ev = (lambda c: (lambda t, x: np.sum((x - c) ** 2) - rtrap ** 2))(A[j])
        ev.terminal = True; ev.direction = -1; evs.append(ev)
    sol = solve_ivp(f, (0, 40), x0, method='DOP853', rtol=1e-10, atol=1e-12, events=evs)
    for j, te in enumerate(sol.t_events):
        if len(te):
            return j
    return None

def analyse(A, rng):
    cps = crit_points(A, rng)
    nm = normalise(A)
    if nm is None:
        return None
    perm, mir, M, B = nm
    Minv = np.linalg.inv(M)
    res = []
    for x, rp in cps:
        xb = x.copy()
        if mir: xb[1] *= -1
        w = mob(Minv, stereo(xb))
        ang = (np.degrees(np.angle(w)) + 360) % 360
        res.append(dict(kind='max' if rp < 1 else 'sad', sector=int(ang // 60), ang=float(ang), inside=bool(abs(w) < 1), absw=float(abs(w)), rp=float(rp)))
    # zero graph (labels: normalised index j means zero omega^j)
    dmin = min(np.linalg.norm(B[i] - B[j]) for i in range(3) for j in range(i))
    rtrap = 0.05 * dmin
    for r, (x, rp) in zip(res, cps):
        if r['kind'] != 'sad':
            continue
        xb = x.copy()
        if mir: xb[1] *= -1
        H, E = shess(xb, B)
        ev, V = np.linalg.eigh(H)
        v = E @ V[:, 0]     # descending direction (negative eigenvalue)
        ends = []
        for s in (1, -1):
            x0 = xb * np.cos(1e-6) + s * v * np.sin(1e-6)
            ends.append(desc_end(x0, B, rtrap))
        r['zeros'] = sorted(ends) if None not in ends else None
    return res

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    nsamp = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    stats = {}
    examples = []
    for it in range(nsamp):
        A = rng.standard_normal((3, 3)); A /= np.linalg.norm(A, axis=1)[:, None]
        res = analyse(A, rng)
        if res is None:
            continue
        M_ = sum(r['kind'] == 'max' for r in res)
        key = (M_, tuple(sorted((r['kind'], r['sector'], r['inside'], tuple(r['zeros']) if r.get('zeros') else None) for r in res)))
        stats[key] = stats.get(key, 0) + 1
    for k, v in sorted(stats.items(), key=lambda kv: -kv[1]):
        print(v, k)
