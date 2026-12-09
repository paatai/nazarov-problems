"""Certified cover, version 3, in the coordinates (Re k, Im k, l), k = wc rho^2, rho = e^l (as cover2.py).
Changes w.r.t. cover2: box enclosures contain the closed box exactly (arb union of the float endpoints); split rule
weights l by 2; a child first tries its parent's best polygon; statuses
  outside  : enclosure surely misses Ch
  notch    : centre not in Ch (split like failed)
  nocenter : centre in Ch but not in Omega (split only while level < 2)
  failed   : no certificate after maxsplit (best centre margin recorded)
  certified: polygon verified on the whole box by certify.poly_certified (Lemma C1 for every c in Ch in the box).
Output lines: kx0 kx1 ky0 ky1 l0 l1 status m margin verts.
usage: python3 cover3.py kx0 kx1 nkx ky0 ky1 nky l0 l1 nl maxsplit out.txt [nproc]"""
import sys, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from flint import arb, acb
from clib import named_crit, best_chord, in_Ch
from poly import unpack, path_ok, poly_margin
import certify as C


def encl(cell):
    kx0, kx1, ky0, ky1, l0, l1 = cell
    k = acb(arb(kx0).union(arb(kx1)), arb(ky0).union(arb(ky1)))
    l = arb(l0).union(arb(l1))
    return k * (-2 * l).exp(), (2 * l).exp()


def chord_verts(th, r):
    e = np.exp(1j * th); h = np.sqrt(1 - r * r)
    return [e * (r - 1j * h) * (1 + 1e-6), e * (r + 1j * h) * (1 + 1e-6)]


def opt_poly(wc, rho, th, r, m, trials=2, maxiter=1500):
    e = np.exp(1j * th); h = np.sqrt(1 - r * r)
    P0 = e * (r - 1j * h); P1 = e * (r + 1j * h)
    x0 = [np.degrees(np.angle(P0)) % 360, np.degrees(np.angle(P1)) % 360]
    for j in range(m):
        q = P0 + (j + 1) / (m + 1) * (P1 - P0)
        x0 += [q.real, q.imag]
    x0 = np.array(x0)

    def f(p):
        v = unpack(p, m)
        if not path_ok(v):
            return 10.0
        return -poly_margin(v, wc, rho, 300)
    best = (-f(x0), x0)
    for trial in range(trials):
        xs = x0 if trial == 0 else x0 + np.random.default_rng(trial).normal(0, 0.05, len(x0)) * np.r_[[20, 20], [1] * (2 * m)]
        res = minimize(f, xs, method='Nelder-Mead', options=dict(xatol=1e-6, fatol=1e-8, maxiter=maxiter, adaptive=True))
        if -res.fun > best[0]:
            best = (-res.fun, res.x)
    v = list(unpack(best[1], m))
    mm = poly_margin(v, wc, rho, 2000)
    v[0] *= (1 + 1e-6); v[-1] *= (1 + 1e-6)
    return mm, v


def try_cell(args):
    cell, hint, level = args
    wc, rho2 = encl(cell)
    if (wc.imag < 0) or (C.SQ3 * wc.real - wc.imag < 0) or (C.abs2(wc) + rho2 < 1):
        return cell, 'outside', 0, 0.0, [], None, level
    if hint is not None:
        ok, ev, why = C.poly_certified(hint, wc, rho2)
        if ok:
            return cell, 'certified', len(hint) - 2, -1.0, hint, hint, level
    kx0, kx1, ky0, ky1, l0, l1 = cell
    rho = np.exp((l0 + l1) / 2); k = complex((kx0 + kx1) / 2, (ky0 + ky1) / 2)
    wcm = k / rho ** 2
    if not in_Ch(wcm, rho):
        return cell, 'notch', 0, 0.0, [], hint, level
    d = named_crit(wcm, rho)
    if d['mp'] is None or d['sp'] is None:
        return cell, 'nocenter', 0, 0.0, [], hint, level
    mc, th, r = best_chord(wcm, rho, nth=25, nr=25)
    best = (-np.inf, hint)
    if th is None:
        return cell, 'failed', 0, -np.inf, [], hint, level
    v = chord_verts(th, r)
    best = (mc, v)
    if mc > 0.002:
        ok, ev, why = C.poly_certified(v, wc, rho2)
        if ok:
            return cell, 'certified', 0, mc, v, v, level
    for m in (1, 2):
        mm, v = opt_poly(wcm, rho, th, r, m)
        if mm > best[0]:
            best = (mm, v)
        if mm > 0.002:
            ok, ev, why = C.poly_certified(v, wc, rho2)
            if ok:
                return cell, 'certified', m, mm, v, v, level
    return cell, 'failed', 0, best[0], [], best[1], level


def split(cell):
    kx0, kx1, ky0, ky1, l0, l1 = cell
    wx, wy, wl = (kx1 - kx0), (ky1 - ky0), 2 * (l1 - l0)
    if wx >= wy and wx >= wl:
        m = (kx0 + kx1) / 2; return [(kx0, m, ky0, ky1, l0, l1), (m, kx1, ky0, ky1, l0, l1)]
    if wy >= wl:
        m = (ky0 + ky1) / 2; return [(kx0, kx1, ky0, m, l0, l1), (kx0, kx1, m, ky1, l0, l1)]
    m = (l0 + l1) / 2; return [(kx0, kx1, ky0, ky1, l0, m), (kx0, kx1, ky0, ky1, m, l1)]


if __name__ == '__main__':
    a = sys.argv[1:]
    kx0, kx1, ky0, ky1, l0, l1 = map(float, (a[0], a[1], a[3], a[4], a[6], a[7]))
    nkx, nky, nl, maxsplit = map(int, (a[2], a[5], a[8], a[9]))
    out = a[10]; nproc = int(a[11]) if len(a) > 11 else 2
    X = np.linspace(kx0, kx1, nkx + 1); Y = np.linspace(ky0, ky1, nky + 1); L = np.linspace(l0, l1, nl + 1)
    todo = [((X[i], X[i + 1], Y[j], Y[j + 1], L[q], L[q + 1]), None, 0)
            for i in range(nkx) for j in range(nky) for q in range(nl)]
    t0 = time.time(); level = 0
    with Pool(nproc) as pool, open(out, 'w') as fo:
        while todo and level <= maxsplit:
            nxt = []
            for cell, st, m, mg, v, hint, lev in pool.imap_unordered(try_cell, todo, chunksize=1):
                if lev < maxsplit and (st in ('failed', 'notch') or (st == 'nocenter' and lev < 2)):
                    nxt += [(c, hint, lev + 1) for c in split(cell)]
                    continue
                vs = ' '.join(f"{z.real!r},{z.imag!r}" for z in v)
                fo.write(' '.join(repr(float(t)) for t in cell) + f" {st} {m} {mg:.5f} {vs}\n"); fo.flush()
            print(f"level {level}: {len(todo)} cells, {len(nxt)} to split, {time.time() - t0:.0f}s", flush=True)
            todo = nxt; level += 1
