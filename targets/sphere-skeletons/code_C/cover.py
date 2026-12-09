"""Driver: certified cover of a region of the (w0, fr)-parametrisation of Omega by cells on which a polygonal barrier
(Lemma C1) is verified in ball arithmetic.  Output lines: ra rb pa pb fa fb status m verts  (angles in degrees).
usage: python3 cover.py ra rb nr pa pb np fa fb nf maxsplit out.txt [nproc]"""
import sys, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from multiprocessing import Pool
from clib import W, klein_to_uhs, in_Ch, named_crit
from poly import best_poly
from clib import best_chord
import certify as C


def center_param(r0, ph, fr):
    w0 = r0 * np.exp(1j * ph)
    k = 2 * r0 * (1 + r0 ** 2) / (1 + r0 ** 4)
    lam = fr / (1 + k)
    c = (1 - lam) * W(w0) + lam * W(1 / w0 ** 2)
    return klein_to_uhs(c)


def candidate_polys(wc, rho):
    """float candidates, best first: chord, 1-vertex, 2-vertex polygons (endpoints pushed just outside C0)."""
    out = []
    mc, th, r = best_chord(wc, rho)
    e = np.exp(1j * th); h = np.sqrt(1 - r * r)
    out.append((mc, [e * (r - 1j * h) * (1 + 1e-6), e * (r + 1j * h) * (1 + 1e-6)]))
    for m in (1, 2):
        mm, v, _ = best_poly(wc, rho, m=m)
        v = list(v); v[0] *= (1 + 1e-6); v[-1] *= (1 + 1e-6)
        out.append((mm, v))
    out.sort(key=lambda x: -x[0])
    return out


def try_cell(cell):
    ra, rb, pa, pb, fa, fb = cell
    wc, rho2 = C.cell_params(ra, rb, np.radians(pa), np.radians(pb), fa, fb)
    # skip cells whose image certainly misses Ch (c3 <= 0 <=> |wc|^2 + rho^2 <= 1, or arg outside)
    R2 = C.abs2(wc) + rho2
    if R2 < 1 or wc.imag < 0 or C.SQ3 * wc.real - wc.imag < 0:
        return cell, 'outside', 0, []
    wcm, rhom = center_param((ra + rb) / 2, np.radians((pa + pb) / 2), (fa + fb) / 2)
    if not in_Ch(wcm, rhom):
        cand_c = None
    try:
        cands = candidate_polys(wcm, rhom)
    except Exception as ex:
        return cell, 'error', 0, []
    for mm, v in cands:
        if mm <= 0:
            continue
        ok, ev, why = C.poly_certified(v, wc, rho2)
        if ok:
            return cell, 'certified', len(v) - 2, v
    return cell, 'failed', 0, []


def split(cell):
    ra, rb, pa, pb, fa, fb = cell
    # split the dimension with the largest normalised width
    wr, wp, wf = (rb - ra) / 0.05, (pb - pa) / 5.0, (fb - fa) / 0.05
    if wr >= wp and wr >= wf:
        m = (ra + rb) / 2; return [(ra, m, pa, pb, fa, fb), (m, rb, pa, pb, fa, fb)]
    if wp >= wf:
        m = (pa + pb) / 2; return [(ra, rb, pa, m, fa, fb), (ra, rb, m, pb, fa, fb)]
    m = (fa + fb) / 2; return [(ra, rb, pa, pb, fa, m), (ra, rb, pa, pb, m, fb)]


if __name__ == '__main__':
    ra, rb, nr, pa, pb, npp, fa, fb, nf, maxsplit = sys.argv[1:11]
    out = sys.argv[11]; nproc = int(sys.argv[12]) if len(sys.argv) > 12 else 2
    ra, rb, pa, pb, fa, fb = map(float, (ra, rb, pa, pb, fa, fb)); nr, npp, nf, maxsplit = map(int, (nr, npp, nf, maxsplit))
    R = np.linspace(ra, rb, nr + 1); Pp = np.linspace(pa, pb, npp + 1); F = np.linspace(fa, fb, nf + 1)
    todo = [(R[i], R[i + 1], Pp[j], Pp[j + 1], F[l], F[l + 1]) for i in range(nr) for j in range(npp) for l in range(nf)]
    t0 = time.time()
    with Pool(nproc) as pool, open(out, 'w') as fo:
        level = 0
        while todo and level <= maxsplit:
            nxt = []
            for cell, st, m, v in pool.imap_unordered(try_cell, todo, chunksize=1):
                if st == 'failed' and level < maxsplit:
                    nxt += split(cell)
                    continue
                vs = ' '.join(f"{z.real!r},{z.imag!r}" for z in v)
                fo.write(f"{cell[0]!r} {cell[1]!r} {cell[2]!r} {cell[3]!r} {cell[4]!r} {cell[5]!r} {st} {m} {vs}\n")
                fo.flush()
            print(f"level {level}: {len(todo)} cells processed, {len(nxt)} to split, {time.time() - t0:.0f}s", flush=True)
            todo = nxt; level += 1
