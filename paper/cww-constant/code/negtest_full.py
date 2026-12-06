"""Negative control: run all strips at a p for which negclaim.py proves that U is not a supersolution; the verifier
must not report success.  usage: python3 negtest_full.py cert.npz p ny maxboxes [nproc]   (nproc: default 8)"""
import sys, time, numpy as np
from multiprocessing import Pool
import upper_verify as UV

cert, p, ny, mb = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
_W = None
def init():
    global _W
    X, V = UV.prepare_W(cert); _W = UV.Wfun(X, V, 14, p)
def work(j):
    y0, y1 = j
    r = _W.verify_strip(y0, y1, maxboxes=mb)
    return y0, y1, len(r['fails'])
if __name__ == '__main__':
    X, V = UV.prepare_W(cert); W0 = UV.Wfun(X, V, 14, p)
    e = np.linspace(1.0, W0.xstar, ny + 1); e[-1] = W0.xstar
    jobs = [(float(e[i]), float(e[i + 1])) for i in range(ny)]
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    t0 = time.time()
    with Pool(nproc, initializer=init) as pool:
        res = pool.map(work, jobs)
    bad = [r for r in res if r[2] > 0]
    print('p=%d: %d of %d strips have failed boxes (%.0fs); first: %s' % (p, len(bad), ny, time.time() - t0,
                                                                         ['[%.4f,%.4f]' % r[:2] for r in bad[:8]]))
