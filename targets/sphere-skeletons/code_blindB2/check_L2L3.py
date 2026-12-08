"""Evidence for L2 and L3 (blind reconstruction B2).  Usage: python3 check_L2L3.py MODE N SEED
MODE = 'K'     : c uniform (Klein) in the chamber K; checks the tile structure of K5 and L2
                 (delta(s2) joins omega, omega^2 inside R2 = cl(O2 u O3); delta(s5) joins 1, omega^2 inside R5 = cl(O3 u O4 u O5)).
MODE = 'Omega' : c in Omega_K sampled through (w, nu), w in O0, |w|/(1+|w|^2) < nu < 1/2 (level-1 K5(d));
                 additionally follows delta(s') and checks: it stays in |w| >= 1, does not cross alpha2 u alpha5,
                 ends at zeros; records the zero pair and the skeleton type given by the L3 table, and the
                 smallest distance of delta(s') to s2, s5.
"""
import sys
import numpy as np
from flow_w import (W, Winv, Z, critical_points, tile, descending_ends, zero_radius, in_K, follow)

mode = sys.argv[1] if len(sys.argv) > 1 else 'K'
n = int(sys.argv[2]) if len(sys.argv) > 2 else 50
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
ZN = ['1', 'w', 'w2']


def c_of(w, nu):
    r = abs(w); A = 2 * r / (1 + r * r); B = 2 * r * r / (1 + r ** 4)
    mu = nu * A / B; lam = mu / (1 + mu)
    return (1 - lam) * W(w) + lam * W(1 / w ** 2)


def to_v(path):
    """Projection from the south pole W(0): v = 1/w; E_out = {xi3 >= 0} goes to |v| <= 1."""
    return (path[:, 0] - 1j * path[:, 1]) / (1 + path[:, 2])


def seg_cross(p, q):
    """Do the polylines p, q (complex arrays) cross?  Ignores the last 2 % of each (near the common zero)."""
    p = p[: max(2, int(len(p) * 0.98))]; q = q[: max(2, int(len(q) * 0.98))]
    a1, a2 = p[:-1], p[1:]
    for k in range(len(q) - 1):
        b1, b2 = q[k], q[k + 1]
        lo = min(b1.real, b2.real); hi = max(b1.real, b2.real)
        m = (np.maximum(a1.real, a2.real) >= lo) & (np.minimum(a1.real, a2.real) <= hi)
        lo = min(b1.imag, b2.imag); hi = max(b1.imag, b2.imag)
        m &= (np.maximum(a1.imag, a2.imag) >= lo) & (np.minimum(a1.imag, a2.imag) <= hi)
        if not m.any():
            continue
        A1, A2 = a1[m], a2[m]
        def cr(u, v):
            return (np.conj(u) * v).imag
        d1 = cr(A2 - A1, b1 - A1); d2 = cr(A2 - A1, b2 - A1)
        d3 = cr(b2 - b1, A1 - b1); d4 = cr(b2 - b1, A2 - b1)
        if np.any((d1 * d2 < 0) & (d3 * d4 < 0)):
            return True
    return False


def in_region(path, region):
    w = np.array([Winv(x) if x[2] < 1 - 1e-12 else 1e300 for x in path])
    r = np.abs(w); th = np.angle(w) % (2 * np.pi)
    tol = 1e-6
    ok_r = np.all(r >= 1 - tol)
    if region == 'R2':
        return ok_r and np.all((th >= 2 * np.pi / 3 - tol) & (th <= 4 * np.pi / 3 + tol) | (r > 1e8))
    if region == 'R5':
        return ok_r and np.all(((th >= np.pi - tol) | (th <= tol)) | (r > 1e8))
    return ok_r


stats = {}
types = {}
gaps = []
fails = 0
done = 0
while done < n:
    if mode == 'K':
        c = rng.normal(size=3); c *= rng.uniform() ** (1 / 3) / np.linalg.norm(c)
        if not in_K(c):
            continue
    elif mode == 'OmegaU':
        c = rng.normal(size=3); c *= rng.uniform() ** (1 / 3) / np.linalg.norm(c)
        if not in_K(c):
            continue
        if sum(1 for p in critical_points(c) if p['kind'] == 'max') != 2:
            continue
    elif mode == 'OmegaF':
        r = 1 + np.exp(rng.uniform(-3, 3)); th = rng.uniform(0.02, np.pi / 3 - 0.02)
        w = r * np.exp(1j * th)
        nu = 0.5 - (0.5 - r / (1 + r * r)) * np.exp(rng.uniform(-9, -2))
        c = c_of(w, nu)
        if not in_K(c):
            continue
    else:
        r = 1 + np.exp(rng.uniform(-4, 2.5)); th = rng.uniform(0.02, np.pi / 3 - 0.02)
        w = r * np.exp(1j * th)
        nu = rng.uniform(r / (1 + r * r), 0.5)
        c = c_of(w, nu)
        if not in_K(c):
            stats['not in K (sampling error)'] = stats.get('not in K (sampling error)', 0) + 1
            continue
    pts = critical_points(c)
    if any(p['kind'] == 'deg' for p in pts):
        stats['degenerate'] = stats.get('degenerate', 0) + 1
        continue
    tiles = sorted((tile(p['x']), p['kind']) for p in pts)
    key = tuple(tiles)
    expected1 = (('I0', 'max'), ('O2', 'sad'), ('O5', 'sad'))
    expected2 = tuple(sorted(expected1 + (('O0', 'max'), ('O0', 'sad'))))
    if key not in (expected1, expected2):
        stats['tile pattern ' + str(key)] = stats.get('tile pattern ' + str(key), 0) + 1
        fails += 1
        done += 1
        continue
    M = sum(1 for p in pts if p['kind'] == 'max')
    sad = {tile(p['x']): p for p in pts if p['kind'] == 'sad'}
    rz = zero_radius(c)
    res = {}
    paths = {}
    for name, region in (('O2', 'R2'), ('O5', 'R5')):
        s = sad[name]
        others = [q for q in pts if q['kind'] == 'sad' and q is not s]
        ends, pth = descending_ends(s, c, others, rz, record=True)
        res[name] = tuple(sorted(ZN[e[1]] if e[0] == 'zero' else e[0] for e in ends))
        paths[name] = pth
        cont = all(in_region(p, region) for p in pth)
        stats[name + ' contained in ' + region] = stats.get(name + ' contained in ' + region, 0) + int(cont)
    ok2 = res['O2'] == ('w', 'w2'); ok5 = res['O5'] == ('1', 'w2')
    stats['L2 delta(s2) = {w,w2}'] = stats.get('L2 delta(s2) = {w,w2}', 0) + int(ok2)
    stats['L2 delta(s5) = {1,w2}'] = stats.get('L2 delta(s5) = {1,w2}', 0) + int(ok5)
    if not (ok2 and ok5):
        print('L2 FAILURE?', c, res, flush=True)
    if mode != 'K' and M == 2:
        s = sad['O0']
        others = [sad['O2'], sad['O5']]
        ends, pth = descending_ends(s, c, others, rz, record=True)
        pair = tuple(sorted(ZN[e[1]] if e[0] == 'zero' else 'SADDLE' if e[0] == 'saddle' else 'fail' for e in ends))
        tab = {('1', 'w'): '(2) theta', ('1', 'w2'): '(3)', ('w', 'w2'): '(3)', ('w2', 'w2'): '(5)', ('1', '1'): '(6)', ('w', 'w'): '(6)'}
        typ = tab.get(pair, 'connection/fail ' + str(pair))
        types[typ] = types.get(typ, 0) + 1
        inE = all(in_region(p, 'E') for p in pth)
        cross = any(seg_cross(to_v(p), to_v(q)) for p in pth for q in paths['O2'] + paths['O5'])
        stats["delta(s') in |w|>=1"] = stats.get("delta(s') in |w|>=1", 0) + int(inE)
        stats["delta(s') crosses alpha2/alpha5"] = stats.get("delta(s') crosses alpha2/alpha5", 0) + int(cross)
        g2 = min(np.min(np.linalg.norm(p - sad['O2']['x'], axis=1)) for p in pth)
        g5 = min(np.min(np.linalg.norm(p - sad['O5']['x'], axis=1)) for p in pth)
        gaps.append((min(g2, g5), c))
    stats['M=%d' % M] = stats.get('M=%d' % M, 0) + 1
    done += 1
    if done % 25 == 0:
        print(done, stats, types, flush=True)

print('FINAL', mode, n)
for k, v in sorted(stats.items()):
    print('  ', k, ':', v)
print('types:', types)
if gaps:
    gaps.sort(key=lambda g: g[0])
    print("smallest distances of delta(s') to {s2, s5} (chordal, w-sphere):", [round(g[0], 5) for g in gaps[:5]])
    print('  at c =', [list(np.round(g[1], 5)) for g in gaps[:3]])
