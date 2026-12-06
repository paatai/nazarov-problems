"""Driver: certify D(a,b) >= 0 on the box region for U = W((1-2^-p) .).

usage: python3 verify.py P NPROC [amin amax]   (amin/amax optional: restrict a-range, for tests)

Box region (complement handled by Lemmas in blind_reconstruction_2.md):
  a in [0.1, 1] (bridge cells)  x  b in [1, 10]
  a in [1, sqrt3+]  (PL / tail) x  b in [1, 3]
"""
import sys, time, math, os
import multiprocessing as mpc

NB0 = 9          # initial bridge level for a-cells
GROUP = 8        # PL cells per initial interval


def initial_boxes(V, amin=0.0, amax=10.0):
    W = V.W
    a_ints = []
    for j in range(2 ** (NB0 - 1)):
        lo, hi = V.iv_float(('B', j, NB0))
        if hi >= 0.1:
            a_ints.append(('B', j, NB0))
    pl = []
    k = 0
    while k < W.N:
        k2 = min(k + GROUP, W.N)
        pl.append(('P', W.Xf[k], W.Xf[k2]))
        k = k2
    a_ints += pl
    a_ints.append(('T', W.xv, 1.7330))
    b_PL = list(pl)
    b_T3 = []
    x = W.xv
    for edge in [1.8] + [1.8 + 0.05 * i for i in range(1, 25)]:
        b_T3.append(('T', x, edge)); x = edge
    b_T10 = list(b_T3)
    for i in range(1, 29):
        e = 3.0 + 0.25 * i
        b_T10.append(('T', x, e)); x = e
    assert b_T3[-1][2] == 3.0 and b_T10[-1][2] == 10.0, (b_T3[-1], b_T10[-1])
    boxes = []
    for Ia in a_ints:
        alo, ahi = V.iv_float(Ia)
        if ahi < amin or alo > amax:
            continue
        bl = b_PL + (b_T10 if Ia[0] == 'B' else b_T3)
        for Ib in bl:
            boxes.append((Ia, Ib))
    return boxes


def worker(args):
    wid, p, boxes = args
    from boxes import Verifier
    V = Verifier(p)
    t0 = time.time()
    leaves = 0
    fails = []
    minlb = math.inf
    argmin = None
    for i, (Ia, Ib) in enumerate(boxes):
        n, f, mlb, am = V.verify_box(Ia, Ib)
        leaves += n
        fails += f
        if mlb < minlb:
            minlb, argmin = mlb, am
        if i % 20000 == 0:
            print('[w%d] %d/%d init boxes, leaves=%d fails=%d minlb=%.3e t=%.0fs' % (
                wid, i, len(boxes), leaves, len(fails), minlb, time.time() - t0), flush=True)
    return wid, leaves, fails, minlb, dict(V.stats), time.time() - t0, argmin


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    amin = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    amax = float(sys.argv[4]) if len(sys.argv) > 4 else 10.0
    from boxes import Verifier
    V0 = Verifier(p, verbose=True)
    print('p=%d lambda=1-2^-%d eps=%s, small-tau strips=%d min tau0=%.6g' % (
        p, p, V0.eps.str(10), len(V0.st.ts), min(V0.st.ts)))
    boxes = initial_boxes(V0, amin, amax)
    print('initial boxes:', len(boxes), ' a-range restriction [%g,%g]' % (amin, amax), flush=True)
    chunks = [(w, p, boxes[w::nproc]) for w in range(nproc)]
    t0 = time.time()
    if nproc == 1:
        res = [worker(chunks[0])]
    else:
        with mpc.Pool(nproc) as pool:
            res = pool.map(worker, chunks)
    leaves = sum(r[1] for r in res)
    fails = sum((r[2] for r in res), [])
    best = min(res, key=lambda r: r[3])
    minlb = best[3]
    stats = {}
    for r in res:
        for k, v in r[4].items():
            stats[k] = stats.get(k, 0) + v
    print('RESULT p=%d: verified leaf boxes=%d, failed initial boxes=%d, min certified Taylor lower bound=%.3e, wall=%.0fs' % (
        p, leaves, len(fails), minlb, time.time() - t0))
    print('stats:', stats)
    if best[6] is not None:
        Ia, Ib, R = best[6]
        print('min lower bound attained on box a in [%.9f,%.9f], b in [%.9f,%.9f], y in [%.7f,%.7f], tau in [%.7f,%.7f]' % (
            R['a'] + R['b'] + R['y'] + R['tau']))
    neg = [f for f in fails if f[4].startswith('certified')]
    print('failure reasons: certified D<0 at a point: %d, min width: %d, node budget: %d, other: %d' % (
        len(neg), sum(f[4] == 'min width reached' for f in fails),
        sum(f[4] == 'node budget exceeded' for f in fails),
        sum(not f[4].startswith('certified') and f[4] not in ('min width reached', 'node budget exceeded')
            for f in fails)))
    show = sorted(neg, key=lambda f: float(f[4].split('D <= [')[1].split()[0]))[:15] + \
        [f for f in fails if not f[4].startswith('certified')][:10]
    for f in show:
        Ia, Ib, lb, R, why = f
        print('  FAIL a=[%.9f,%.9f] b=[%.9f,%.9f] y=[%.7f,%.7f] tau=[%.7f,%.7f] lb=%.3e : %s' % (
            R['a'] + R['b'] + R['y'] + R['tau'] + (lb, why)))
    return len(fails)


if __name__ == '__main__':
    main()
