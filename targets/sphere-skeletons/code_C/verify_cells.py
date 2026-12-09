"""Independent re-verification of every 'certified' line of cover output files (cover2/3/4 formats), or of the lines of
its own output files (format kx0 kx1 ky0 ky1 l0 l1 m v0 v1 ...).
For each line: the closed box [kx0,kx1] x [ky0,ky1] x [l0,l1] is enclosed exactly (arb union of the endpoints) and the
stored polygon is re-checked (topology (a), (b) of Lemma C1 by exact sign tests, crossing condition (c) by G > 0 on every
segment), first in the affine form certify.poly_certified_aff over the enclosure of (Re wc, Im wc, |wc|^2 + rho^2), and,
if that fails, by certify.poly_certified over the enclosure of (wc, rho^2); either check is rigorous.
Writes the passing boxes with their polygons ("kx0 kx1 ky0 ky1 l0 l1 m v0 v1 ...", v = re,im) to files
<prefix>_<j>.txt of at most 3000 lines each.
usage: python3 verify_cells.py prefix nproc file1 [file2 ...]"""
import sys
from multiprocessing import Pool
from flint import arb, acb
import certify as C


def encl(kx0, kx1, ky0, ky1, l0, l1):
    k = acb(arb(kx0).union(arb(kx1)), arb(ky0).union(arb(ky1)))
    l = arb(l0).union(arb(l1))
    return k * (-2 * l).exp(), (2 * l).exp()


def num(t):
    """float literal, possibly written as np.float64(<shortest round-trip repr>) by numpy >= 2 (exact either way)."""
    return float(t.replace('np.float64(', '').replace(')', ''))


def check(item):
    box, verts, src = item
    kx = arb(box[0]).union(arb(box[1])); ky = arb(box[2]).union(arb(box[3])); l = arb(box[4]).union(arb(box[5]))
    e2 = (-2 * l).exp()
    ok, ev, why = C.poly_certified_aff(verts, kx * e2, ky * e2, (kx ** 2 + ky ** 2) * (-4 * l).exp() + (2 * l).exp())
    if not ok:
        wc, rho2 = encl(*box)
        ok, ev, why = C.poly_certified(verts, wc, rho2)
    return box, verts, src, ok, why


if __name__ == '__main__':
    prefix = sys.argv[1]; nproc = int(sys.argv[2])
    items = []
    for f in sys.argv[3:]:
        for line in open(f):
            s = line.split()
            if len(s) < 9:
                continue
            if s[6] == 'certified':
                start = 8 if ',' in s[8] else 9
            elif s[6].isdigit():
                start = 7
            else:
                continue
            items.append((list(map(float, s[:6])), [complex(*map(num, t.split(','))) for t in s[start:]], f))
    good = []; nfail = 0
    with Pool(nproc) as pool:
        for box, verts, src, ok, why in pool.imap(check, items, chunksize=4):
            if ok:
                good.append((box, verts))
            else:
                nfail += 1; print("FAIL", src, box, why)
    print(f"verified boxes: {len(good)}, failed: {nfail}")
    for j in range(0, len(good), 3000):
        with open(f"{prefix}_{j // 3000 + 1}.txt", 'w') as fo:
            for box, verts in good[j:j + 3000]:
                fo.write(' '.join(repr(t) for t in box) + f" {len(verts) - 2} " +
                         ' '.join(f"{z.real!r},{z.imag!r}" for z in verts) + "\n")
