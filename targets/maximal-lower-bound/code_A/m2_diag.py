"""||T 1_E||_p^p / |E| for hierarchical E (diagonal sets in R^2) vs the 1D ratio ||M 1_E||_p^p/|E|.
T = strong maximal function of {(x,y): y-x in E} (see trap.py).  Gauss-Legendre in every gap,
log-Gauss-Legendre in the two tails; same nodes for T and M so quadrature errors largely cancel."""
import sys
import numpy as np
from multiprocessing import Pool
from hier import hier_set, IntervalSet
from trap import T_at

A = B = None


def init(a, b):
    global A, B
    A, B = a, b


def work(u):
    T, m, kl, kr = T_at(A, B, u)
    return T, m


def nodes(m, K, nq=12, ntail=40):
    a, b = hier_set(m, K)
    x, w = np.polynomial.legendre.leggauss(nq)
    us, ws = [], []
    for lo, hi in zip(b[:-1], a[1:]):
        us.append(0.5 * (hi - lo) * x + 0.5 * (hi + lo)); ws.append(0.5 * (hi - lo) * w)
    H = b[-1] - a[0]
    xt, wt = np.polynomial.legendre.leggauss(ntail)
    lr0, lr1 = np.log(1e-4), np.log(1e3 * H)            # r in [1e-4, 1e3 H], measure dr = r dlog r
    lr = 0.5 * (lr1 - lr0) * xt + 0.5 * (lr1 + lr0)
    wr = 0.5 * (lr1 - lr0) * wt * np.exp(lr)
    us.append(a[0] - np.exp(lr)); ws.append(wr)
    us.append(b[-1] + np.exp(lr)); ws.append(wr)
    return a, b, np.concatenate(us), np.concatenate(ws), H


def run(m, K, ps, nq=12):
    a, b, us, ws, H = nodes(m, K, nq)
    with Pool(8, initializer=init, initargs=(a, b)) as P:
        res = np.array(P.map(work, us, chunksize=8))
    T, M = res[:, 0], res[:, 1]
    E = np.sum(b - a)
    Rmax = 1e3 * H
    out = []
    for p in ps:
        tail = 2 * E ** p * (Rmax + H) ** (1 - p) / (p - 1)   # beyond 1e3 H both ~ E/(r+H)
        rT = (E + np.sum(ws * T ** p) + tail) / E
        rM = (E + np.sum(ws * M ** p) + tail) / E
        exact = IntervalSet(a, b).lp_norm_p(p, nv=20001) / E
        out.append((p, rT, rM, exact))
    return out, np.max(T / np.maximum(M, 1e-300))


if __name__ == '__main__':
    ps = [1.1, 1.25, 1.5, 2.0, 3.0, 5.0]
    for (m, K) in [tuple(map(int, s.split(','))) for s in sys.argv[1:]]:
        out, mx = run(m, K, ps)
        print('m=%d K=%d   max_u T/M = %.4f' % (m, K, mx))
        for (p, rT, rM, ex) in out:
            print('  p=%4.2f  diag(T)=%.5f  1D(M quad)=%.5f  1D(M exact)=%.5f  p/(p-1)=%.4f  '
                  '(p/(p-1))^2=%.4f' % (p, rT, rM, ex, p / (p - 1), (p / (p - 1)) ** 2))
        sys.stdout.flush()
