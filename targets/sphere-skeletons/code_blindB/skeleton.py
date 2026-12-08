"""Skeleton of a configuration of 3 points (evidence only): separatrix integration on S^2 in R^3."""
import numpy as np
from scipy.integrate import solve_ivp
from core import crit_w, config_from_c, chart_to_s2, gradU, hessU, polish_crit


def crit_on_sphere(zc, t):
    A = config_from_c(zc, t)
    pts = []
    for (w, m) in crit_w(zc, t):
        x = chart_to_s2((w - zc) / t)
        x = polish_crit(x, A)
        H, E = hessU(x, A)
        ev, V = np.linalg.eigh(H)
        kind = 'max' if ev[1] < 0 else ('sad' if ev[0] < 0 < ev[1] else 'deg')
        pts.append(dict(x=x, w=w, kind=kind, ev=ev, V=[V[0, k] * E[0] + V[1, k] * E[1] for k in range(2)], E=E))
    if abs(zc) < 1e-14:
        x = chart_to_s2(np.inf); H, E = hessU(x, A); ev, V = np.linalg.eigh(H)
        pts.append(dict(x=x, w=np.inf, kind='max', ev=ev, V=[V[0, k] * E[0] + V[1, k] * E[1] for k in range(2)], E=E))
    return A, pts


def integrate(x0, A, sign, targets, radii, Lmax=40.0):
    """Follow sign*grad_S U (normalised, arc length) from x0 until within radii[j] of targets[j]."""
    def f(s, x):
        g = sign * gradU(x / np.linalg.norm(x), A)
        n = np.linalg.norm(g)
        return g / n if n > 0 else g
    events = []
    for j, (y, r) in enumerate(zip(targets, radii)):
        ev = (lambda y, r: (lambda s, x: np.linalg.norm(x / np.linalg.norm(x) - y) - r))(y, r)
        ev.terminal = True; ev.direction = -1
        events.append(ev)
    sol = solve_ivp(f, (0, Lmax), x0, events=events, rtol=1e-10, atol=1e-12, max_step=0.02)
    for j in range(len(targets)):
        if len(sol.t_events[j]) > 0:
            xe = sol.y_events[j][0]
            return j, xe / np.linalg.norm(xe)
    return None, None


def skeleton(zc, t, eps=1e-6):
    A, pts = crit_on_sphere(zc, t)
    if any(p['kind'] == 'deg' for p in pts):
        return None
    maxs = [p for p in pts if p['kind'] == 'max']
    sads = [p for p in pts if p['kind'] == 'sad']
    # radii
    allpts = [p['x'] for p in pts] + list(A)
    def rad(y, cap):
        d = min(np.linalg.norm(y - z) for z in allpts if np.linalg.norm(y - z) > 1e-12)
        return min(cap, 0.15 * d)
    rmax = [rad(m['x'], 0.03) for m in maxs]
    rA = [rad(a, 0.03) for a in A]
    edges = []   # (saddle index, max index of sigma1, angle1, max index sigma2, angle2)
    dual = []
    for si, s in enumerate(sads):
        vplus = s['V'][1]; vminus = s['V'][0]
        ends = []
        for sg in (1, -1):
            x0 = s['x'] + sg * eps * vplus; x0 /= np.linalg.norm(x0)
            j, xe = integrate(x0, A, +1, [m['x'] for m in maxs], rmax)
            if j is None:
                return None
            m = maxs[j]
            d = xe - m['x']
            ang = np.arctan2(np.dot(d, m['E'][1]), np.dot(d, m['E'][0]))
            ends.append((j, ang))
        edges.append((si, ends[0], ends[1]))
        dd = []
        for sg in (1, -1):
            x0 = s['x'] + sg * eps * vminus; x0 /= np.linalg.norm(x0)
            j, xe = integrate(x0, A, -1, list(A), rA)
            if j is None:
                return None
            dd.append(j)
        dual.append(tuple(sorted(dd)))
    return dict(M=len(maxs), S=len(sads), edges=edges, dual=dual, pts=pts, A=A)


def classify(sk):
    if sk is None:
        return 'fail'
    M, edges = sk['M'], sk['edges']
    if M == 1:
        return '(1)'
    if M != 2:
        return 'M=%d' % M
    k = sum(1 for (_, e1, e2) in edges if e1[0] != e2[0])
    if k == 3:
        return '(2)'
    if k == 2:
        return '(3)'
    if k == 1:
        loops = [e1[0] for (_, e1, e2) in edges if e1[0] == e2[0]]
        if loops[0] != loops[1]:
            return '(4)'
        u = loops[0]
        darts = []
        for (si, e1, e2) in edges:
            for e in (e1, e2):
                if e[0] == u:
                    darts.append((e[1], si))
        darts.sort()
        order = [si for (_, si) in darts]
        pend = [si for (si, e1, e2) in edges if e1[0] != e2[0]][0]
        i = order.index(pend)
        nb = (order[(i - 1) % 5], order[(i + 1) % 5])
        return '(6)' if nb[0] == nb[1] else '(5)'
    return 'k0?'
