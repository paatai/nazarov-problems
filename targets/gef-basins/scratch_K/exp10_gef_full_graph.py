"""Experiment 10: complex GEF, full separatrix graph in a window.

Critical points in |z| < R1; for every saddle trace both descending separatrices (-> zeros) and both
ascending separatrices (-> maxima).  Statistics for zeros / maxima in the inner window |z| < R0:
  S(a), N(a) (distinct neighbouring sinks), deg(m), M(m) (distinct sinks around m),
  skeleton loops (both ascending separatrices of a saddle end at the same maximum),
  loop saddles (both descending separatrices at the same zero), double adjacencies.
Usage: python3 exp10_gef_full_graph.py seed NS
"""
import sys
import numpy as np
from collections import defaultdict
from scipy.integrate import solve_ivp
from gefpoly import Poly

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
NS = int(sys.argv[2]) if len(sys.argv) > 2 else 5
N, R0, R1, RMAX = 170, 3.0, 4.6, 9.0
rng = np.random.default_rng(seed)


def crit_points(P, R, h=0.12):
    pts = []
    xs = np.arange(-R - 0.3, R + 0.3, h)
    for x in xs:
        for y in xs:
            z = x + 1j * y
            if abs(z) > R + 0.3:
                continue
            for _ in range(40):
                f, f1, f2 = P.f(z), P.f1(z), P.f2(z)
                F = f1 - np.conj(z) * f
                A = f2 - np.conj(z) * f1
                B = -f
                det = abs(A) ** 2 - abs(B) ** 2
                if det == 0:
                    break
                u = (-F * np.conj(A) + B * np.conj(F)) / det
                z = z + u
                if abs(u) < 1e-13 or abs(z) > R + 2:
                    break
            if abs(z) < R and abs(P.f1(z) - np.conj(z) * P.f(z)) < 1e-8 * (1 + abs(P.f(z))):
                if all(abs(z - p) > 1e-6 for p in pts):
                    pts.append(z)
    return pts


def trace_asc(P, z0, gmin=1e-5, smax=40.0):
    def rhs(s, y):
        G = P.grad(y[0] + 1j * y[1])
        v = G / abs(G)
        return [v.real, v.imag]

    def ev_stop(s, y):
        return abs(P.grad(y[0] + 1j * y[1])) - gmin
    ev_stop.terminal = True
    ev_stop.direction = -1

    def ev_far(s, y):
        return RMAX - abs(y[0] + 1j * y[1])
    ev_far.terminal = True
    sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], method='DOP853', rtol=1e-10, atol=1e-12,
                    events=[ev_stop, ev_far], max_step=0.02)
    if len(sol.t_events[0]) == 0:
        return None
    z = P.newton_crit(sol.y[0][-1] + 1j * sol.y[1][-1])
    if abs(P.q(z)) >= 1:
        return 'saddle'
    return z


def key(z):
    return (round(z.real, 5), round(z.imag, 5))


agg = defaultdict(float)
Sdist = defaultdict(int)
for it in range(NS):
    xi = (rng.standard_normal(N) + 1j * rng.standard_normal(N)) / np.sqrt(2)
    P = Poly(xi)
    pts = crit_points(P, R1)
    sad = [p for p in pts if abs(P.q(p)) > 1]
    mxs = [p for p in pts if abs(P.q(p)) < 1]
    desc, asc = {}, {}
    for s in sad:
        q = P.q(s)
        ha = np.exp(-0.5j * np.angle(q))
        hd = 1j * ha
        d = []
        for sg in (1, -1):
            path, st, a = P.trace_desc(s + 1e-7 * sg * hd, rmax=RMAX, smax=80)
            d.append(key(a) if st == 'zero' else None)
        desc[key(s)] = d
        u = []
        for sg in (1, -1):
            m = trace_asc(P, s + 1e-7 * sg * ha)
            u.append(key(m) if isinstance(m, complex) else m)
        asc[key(s)] = u
    inner = lambda k: k[0] ** 2 + k[1] ** 2 < R0 ** 2
    # zeros
    Sa = defaultdict(int)
    Na = defaultdict(set)
    for ks, d in desc.items():
        if None in d:
            agg['desc_fail'] += 1
            continue
        for i in (0, 1):
            Sa[d[i]] += 1
            if d[1 - i] != d[i]:
                Na[d[i]].add(d[1 - i])
        if d[0] == d[1] and inner(ks):
            agg['loop_saddles'] += 1
            print(f'seed {seed} it {it}: LOOP SADDLE at {ks} zero {d[0]}', flush=True)
    # completeness of the boundary polygon of B(a): every maximum occurs an even number of times among
    # the ascending ends of the saddles incident to a (with multiplicity)
    maxcount = defaultdict(lambda: defaultdict(int))
    for ks, d in desc.items():
        if None in d:
            continue
        for i in (0, 1):
            for m in asc[ks]:
                maxcount[d[i]][m] += 1
    for a, S in Sa.items():
        if inner(a):
            if any(c % 2 for c in maxcount[a].values()) or any(not isinstance(m, tuple) for m in maxcount[a]):
                agg['zeros_incomplete'] += 1
                continue
            agg['zeros'] += 1
            agg['S'] += S
            agg['N'] += len(Na[a])
            Sdist[S] += 1
            if len(Na[a]) < S:
                agg['N<S'] += 1
    pairs = defaultdict(list)
    for ks, d in desc.items():
        if None not in d and d[0] != d[1]:
            pairs[tuple(sorted(d))].append(ks)
    for pr, lst in pairs.items():
        if len(lst) > 1 and any(inner(k) for k in lst):
            agg['double_adj'] += 1
            print(f'seed {seed} it {it}: DOUBLE ADJACENCY {pr} via saddles {lst}', flush=True)
    # maxima
    deg = defaultdict(int)
    around = defaultdict(set)
    zcount = defaultdict(lambda: defaultdict(int))
    bad = set()
    for ks, u in asc.items():
        for m in u:
            if m is None or m == 'saddle':
                agg['asc_fail'] += 1
                continue
            deg[m] += 1
            if None in desc[ks]:
                bad.add(m)
                continue
            around[m].update(desc[ks])
            for a in desc[ks]:
                zcount[m][a] += 1
        if u[0] == u[1] and isinstance(u[0], tuple) and inner(ks):
            agg['skeleton_loops'] += 1
            print(f'seed {seed} it {it}: SKELETON LOOP saddle {ks} max {u[0]} zeros {desc[ks]}', flush=True)
    for m, dg in deg.items():
        if inner(m):
            if m in bad or any(c % 2 for c in zcount[m].values()):
                agg['maxima_incomplete'] += 1
                continue
            agg['maxima'] += 1
            agg['deg'] += dg
            agg['M'] += len(around[m])
            if len(around[m]) < dg:
                agg['M<deg'] += 1
                print(f'seed {seed} it {it}: M<deg at max {m}: deg {dg}, M {len(around[m])}', flush=True)
    agg['saddles_inner'] += sum(1 for s in sad if abs(s) < R0)
    agg['max_inner_kac'] += sum(1 for m in mxs if abs(m) < R0)
    agg['area'] += np.pi * R0 ** 2
    agg['samples'] += 1
print('AGG', dict(agg))
print('Sdist', dict(sorted(Sdist.items())))
np.save(f'exp10_seed{seed}.npy', np.array([dict(agg), dict(Sdist)], dtype=object), allow_pickle=True)
