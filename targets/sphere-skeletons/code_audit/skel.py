"""Independent skeleton classifier (hostile audit). Traces separatrices of grad_S U on S^2 and returns the
combinatorial map of K (rotation system at maxima), the zero graph G, and a canonical form of the map."""
import numpy as np
from scipy.integrate import solve_ivp
from crit import crit_newton, sgrad, shess, U, tangent_basis

def geo_circle(c, r, n=720):
    e1, e2 = tangent_basis(c)
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    v = np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2
    return c * np.cos(r) + v * np.sin(r)

def trap_radius(c, others, a, sign):
    """largest r (from a geometric sequence) such that sign*grad U points toward c on the geodesic circle."""
    dmin = min(np.arccos(np.clip(c @ o, -1, 1)) for o in others) if len(others) else 1.0
    r = 0.3 * dmin
    for _ in range(40):
        P = geo_circle(c, r)
        ok = True
        for x in P:
            g = sign * sgrad(x, a)
            if g @ (c - x) <= 0:
                ok = False; break
        if ok:
            return r
        r *= 0.7
    raise RuntimeError("no trapping radius")

def classify(a, ngrid=5000, eps=1e-6):
    a = np.asarray(a, float)
    N = len(a)
    C = crit_newton(a, ngrid)
    maxima = [x for x, ev in C if ev[1] < 0]
    saddles = [x for x, ev in C if ev[0] < 0 < ev[1]]
    M, S = len(maxima), len(saddles)
    info = dict(N=N, M=M, S=S, PH=(S - M == N - 2), flags=[])
    if not info['PH']:
        return info
    allc = maxima + saddles
    rmax = [trap_radius(maxima[i], [c for j, c in enumerate(allc) if j != i] + list(a), a, +1) for i in range(M)]
    rzer = [trap_radius(a[i], allc + [a[j] for j in range(N) if j != i], a, -1) for i in range(N)]
    def run(x0, sign, targets, radii, avoid):
        def f(t, x):
            g = sign * sgrad(x, a)
            n = np.linalg.norm(g)
            return g / n - x * (x @ (g / n))
        evs = []
        for c, r in zip(targets, radii):
            rr = 2 * np.sin(r / 2)
            ev = (lambda c, rr: (lambda t, x: np.sum((x - c) ** 2) - rr ** 2))(c, rr)
            ev.terminal = True; ev.direction = -1
            evs.append(ev)
        for c in avoid:
            ev = (lambda c: (lambda t, x: np.sum((x - c) ** 2) - 1e-6))(c)
            ev.terminal = True; ev.direction = -1
            evs.append(ev)
        sol = solve_ivp(f, (0, 30), x0, method='DOP853', rtol=1e-11, atol=1e-13, events=evs)
        for k, te in enumerate(sol.t_events):
            if len(te):
                xe = sol.y_events[k][0]
                return k, xe / np.linalg.norm(xe)
        return None, None
    darts = []      # (saddle index, side) -> (max index, crossing point)
    zeros_of = []
    for si, s in enumerate(saddles):
        H, E = shess(s, a)
        w, V = np.linalg.eigh(H)
        vplus = E @ V[:, 1]; vminus = E @ V[:, 0]
        ends = []
        for side in (0, 1):
            x0 = s * np.cos(eps) + (1 - 2 * side) * vplus * np.sin(eps)
            k, xe = run(x0, +1, maxima, rmax, [c for c in saddles if c is not s])
            if k is None or k >= M:
                info['flags'].append(('asc_fail', si, side)); return info
            ends.append((k, xe))
        darts.append(ends)
        zs = []
        for side in (0, 1):
            x0 = s * np.cos(eps) + (1 - 2 * side) * vminus * np.sin(eps)
            k, xe = run(x0, -1, list(a), rzer, [c for c in saddles if c is not s])
            if k is None or k >= N:
                info['flags'].append(('desc_fail', si, side)); return info
            zs.append(k)
        zeros_of.append(tuple(zs))
    # rotation system: darts d = 2*si + side
    nd = 2 * S
    vert = np.zeros(nd, int)
    ang = np.zeros(nd)
    for si in range(S):
        for side in (0, 1):
            k, xe = darts[si][side]
            d = 2 * si + side
            vert[d] = k
            m = maxima[k]
            e1, e2 = tangent_basis(m)
            ang[d] = np.arctan2(xe @ e2, xe @ e1)    # counterclockwise w.r.t. outward normal m
    sigma = np.zeros(nd, int)
    degs = []
    for k in range(M):
        ds = [d for d in range(nd) if vert[d] == k]
        ds.sort(key=lambda d: ang[d])
        degs.append(len(ds))
        if len(ds) >= 2:
            angs = sorted(ang[d] for d in ds)
            gaps = np.diff(angs + [angs[0] + 2 * np.pi])
            if np.min(gaps) < 1e-6:
                info['flags'].append(('angle_tie', k))
        for i, d in enumerate(ds):
            sigma[d] = ds[(i + 1) % len(ds)]
    alpha = np.array([d ^ 1 for d in range(nd)], dtype=int)
    phi = sigma[alpha]
    seen = np.zeros(nd, bool); faces = []
    for d in range(nd):
        if not seen[d]:
            f = []; e = d
            while not seen[e]:
                seen[e] = True; f.append(e); e = phi[e]
            faces.append(f)
    if S == 0:
        faces = [[]]
    zdeg = np.zeros(N, int)
    for (i, j) in zeros_of:
        zdeg[i] += 1; zdeg[j] += 1
    info.update(maxdeg=sorted(degs), facedeg=sorted(len(f) for f in faces), F=len(faces),
                zero_deg=sorted(zdeg.tolist()), loops_G=sum(1 for i, j in zeros_of if i == j),
                multi_G=len(zeros_of) - len(set(tuple(sorted(p)) for p in zeros_of)),
                loops_K=sum(1 for si in range(S) if darts[si][0][0] == darts[si][1][0]),
                code=canon(sigma, alpha) if S else ())
    info['consistent'] = (info['F'] == N and info['facedeg'] == info['zero_deg'])
    return info

def canon(sigma, alpha):
    nd = len(sigma)
    inv = np.argsort(sigma)
    best = None
    for o in (sigma, inv):
        for d0 in range(nd):
            lab = {d0: 0}; order = [d0]; i = 0
            while i < len(order):
                d = order[i]; i += 1
                for e in (alpha[d], o[d]):
                    if e not in lab:
                        lab[e] = len(order); order.append(e)
            if len(order) < nd:
                return None    # disconnected
            code = tuple((lab[alpha[d]], lab[o[d]]) for d in order)
            if best is None or code < best:
                best = code
    return best
