"""Certified cover in the coordinates (Re k, Im k, l), k = wc rho^2, rho = e^l  (wc = k e^{-2l}, rho^2 = e^{2l}).
For each cell: if the enclosure of wc misses Ch's sector or |wc|^2 + rho^2 <= 1 surely, status 'outside'; otherwise a
barrier polygon is optimised in floating point at the cell centre (only if the centre has 5 critical points) and
verified on the whole cell in ball arithmetic (certify.poly_certified).  Failed cells are bisected up to maxsplit times.
Output lines: kx0 kx1 ky0 ky1 l0 l1 status m verts.
usage: python3 cover2.py kx0 kx1 nkx ky0 ky1 nky l0 l1 nl maxsplit out.txt [nproc]"""
import sys, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool
from flint import arb, acb
from clib import named_crit, best_chord, in_Ch
from poly import best_poly
import certify as C


def encl(cell):
    kx0, kx1, ky0, ky1, l0, l1 = cell
    k = acb(arb((kx0 + kx1) / 2, (kx1 - kx0) / 2), arb((ky0 + ky1) / 2, (ky1 - ky0) / 2))
    l = arb((l0 + l1) / 2, (l1 - l0) / 2)
    rho2 = (2 * l).exp()
    wc = k * (-2 * l).exp()
    return wc, rho2


def candidates(wc, rho):
    mc, th, r = best_chord(wc, rho)
    e = np.exp(1j * th); h = np.sqrt(1 - r * r)
    yield mc, [e * (r - 1j * h) * (1 + 1e-6), e * (r + 1j * h) * (1 + 1e-6)]
    for m in (1, 2):
        mm, v, _ = best_poly(wc, rho, m=m)
        v = list(v); v[0] *= (1 + 1e-6); v[-1] *= (1 + 1e-6)
        yield mm, v


def try_cell(cell):
    wc, rho2 = encl(cell)
    if (wc.imag < 0) or (C.SQ3 * wc.real - wc.imag < 0) or (C.abs2(wc) + rho2 < 1):
        return cell, 'outside', 0, []
    kx0, kx1, ky0, ky1, l0, l1 = cell
    rho = np.exp((l0 + l1) / 2); k = complex((kx0 + kx1) / 2, (ky0 + ky1) / 2)
    wcm = k / rho ** 2
    if not in_Ch(wcm, rho):
        return cell, 'failed', 0, []
    d = named_crit(wcm, rho)
    if d['mp'] is None or d['sp'] is None:
        return cell, 'nocenter', 0, []
    for mm, v in candidates(wcm, rho):
        if mm <= 0.002:
            continue
        ok, ev, why = C.poly_certified(v, wc, rho2)
        if ok:
            return cell, 'certified', len(v) - 2, v
    return cell, 'failed', 0, []


def split(cell):
    kx0, kx1, ky0, ky1, l0, l1 = cell
    wx, wy, wl = (kx1 - kx0), (ky1 - ky0), (l1 - l0) / 4
    if wx >= wy and wx >= wl:
        m = (kx0 + kx1) / 2; return [(kx0, m, ky0, ky1, l0, l1), (m, kx1, ky0, ky1, l0, l1)]
    if wy >= wl:
        m = (ky0 + ky1) / 2; return [(kx0, kx1, ky0, m, l0, l1), (kx0, kx1, m, ky1, l0, l1)]
    m = (l0 + l1) / 2; return [(kx0, kx1, ky0, ky1, l0, m), (kx0, kx1, ky0, ky1, m, l1)]


if __name__ == '__main__':
    a = sys.argv[1:]
    kx0, kx1, nkx, ky0, ky1, nky, l0, l1, nl, maxsplit = a[:10]
    out = a[10]; nproc = int(a[11]) if len(a) > 11 else 2
    kx0, kx1, ky0, ky1, l0, l1 = map(float, (kx0, kx1, ky0, ky1, l0, l1)); nkx, nky, nl, maxsplit = map(int, (nkx, nky, nl, maxsplit))
    X = np.linspace(kx0, kx1, nkx + 1); Y = np.linspace(ky0, ky1, nky + 1); L = np.linspace(l0, l1, nl + 1)
    todo = [(X[i], X[i + 1], Y[j], Y[j + 1], L[q], L[q + 1]) for i in range(nkx) for j in range(nky) for q in range(nl)]
    t0 = time.time(); level = 0
    with Pool(nproc) as pool, open(out, 'w') as fo:
        while todo and level <= maxsplit:
            nxt = []
            for cell, st, m, v in pool.imap_unordered(try_cell, todo, chunksize=2):
                if st == 'failed' and level < maxsplit:
                    nxt += split(cell); continue
                vs = ' '.join(f"{z.real!r},{z.imag!r}" for z in v)
                fo.write(' '.join(repr(float(t)) for t in cell) + f" {st} {m} {vs}\n"); fo.flush()
            print(f"level {level}: {len(todo)} cells, {len(nxt)} to split, {time.time() - t0:.0f}s", flush=True)
            todo = nxt; level += 1
