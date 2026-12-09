"""Certified cover, version 4: as cover3.py, but the crossing condition is verified with the affine form
certify.poly_certified_aff over the enclosure of (Re wc, Im wc, R2 = |wc|^2 + rho^2) of the closed (Re k, Im k, l) box:
X = Re k e^{-2l}, Y = Im k e^{-2l}, Z = |k|^2 e^{-4l} + e^{2l} (arb balls containing the image of the box).
modes:
  python3 cover4.py grid kx0 kx1 nkx ky0 ky1 nky l0 l1 nl maxsplit out.txt nproc
  python3 cover4.py refine maxsplit out.txt nproc file1 [file2 ...]   ('failed' boxes of the files, tried whole first)
Output lines (as cover3): kx0 kx1 ky0 ky1 l0 l1 status m margin verts."""
import sys, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool
from flint import arb
from clib import named_crit, best_chord, in_Ch
from cover3 import chord_verts, opt_poly, split
import certify as C


def encl4(cell):
    kx0, kx1, ky0, ky1, l0, l1 = cell
    kx = arb(kx0).union(arb(kx1)); ky = arb(ky0).union(arb(ky1)); l = arb(l0).union(arb(l1))
    e2 = (-2 * l).exp()
    return kx * e2, ky * e2, (kx ** 2 + ky ** 2) * (-4 * l).exp() + (2 * l).exp()


def try_cell(args):
    cell, hint, level = args
    X, Y, Z = encl4(cell)
    if (Y < 0) or (C.SQ3 * X - Y < 0) or (Z < 1):
        return cell, 'outside', 0, 0.0, [], None, level
    if hint is not None:
        ok, ev, why = C.poly_certified_aff(hint, X, Y, Z)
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
    if th is None:
        return cell, 'failed', 0, -np.inf, [], hint, level
    v = chord_verts(th, r)
    best = (mc, v)
    if mc > 0.002:
        ok, ev, why = C.poly_certified_aff(v, X, Y, Z)
        if ok:
            return cell, 'certified', 0, mc, v, v, level
    for m in (1, 2):
        mm, v = opt_poly(wcm, rho, th, r, m)
        if mm > best[0]:
            best = (mm, v)
        if mm > 0.002:
            ok, ev, why = C.poly_certified_aff(v, X, Y, Z)
            if ok:
                return cell, 'certified', m, mm, v, v, level
    return cell, 'failed', 0, best[0], [], best[1], level


def run(todo, maxsplit, out, nproc, split_nocenter_below=2):
    t0 = time.time(); level = 0
    with Pool(nproc) as pool, open(out, 'w') as fo:
        while todo and level <= maxsplit:
            nxt = []
            for cell, st, m, mg, v, hint, lev in pool.imap_unordered(try_cell, todo, chunksize=1):
                if lev < maxsplit and (st in ('failed', 'notch') or (st == 'nocenter' and lev < split_nocenter_below)):
                    nxt += [(c, hint, lev + 1) for c in split(cell)]
                    continue
                vs = ' '.join(f"{z.real!r},{z.imag!r}" for z in v)
                fo.write(' '.join(repr(float(t)) for t in cell) + f" {st} {m} {mg:.5f} {vs}\n"); fo.flush()
            print(f"level {level}: {len(todo)} cells, {len(nxt)} to split, {time.time() - t0:.0f}s", flush=True)
            todo = nxt; level += 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'grid':
        kx0, kx1, ky0, ky1, l0, l1 = map(float, (a[1], a[2], a[4], a[5], a[7], a[8]))
        nkx, nky, nl, maxsplit = map(int, (a[3], a[6], a[9], a[10]))
        out = a[11]; nproc = int(a[12])
        X = np.linspace(kx0, kx1, nkx + 1); Y = np.linspace(ky0, ky1, nky + 1); L = np.linspace(l0, l1, nl + 1)
        todo = [((X[i], X[i + 1], Y[j], Y[j + 1], L[q], L[q + 1]), None, 0)
                for i in range(nkx) for j in range(nky) for q in range(nl)]
        run(todo, maxsplit, out, nproc)
    else:
        maxsplit = int(a[1]); out = a[2]; nproc = int(a[3])
        todo = []
        for f in a[4:]:
            for line in open(f):
                s = line.split()
                if s[6] == 'failed':
                    todo.append((tuple(map(float, s[:6])), None, 0))
        run(todo, maxsplit, out, nproc, split_nocenter_below=0)
