"""Where does T exceed M?  Per gap order j: weighted mean of T/M - 1 and the contribution of
int (T^p - M^p) / |E| from gaps of order j and from the two tails."""
import sys
import numpy as np
from multiprocessing import Pool
import m2_diag
from m2_diag import nodes, init, work


def run(m, K, ps, nq=12):
    a, b, us, ws, H = nodes(m, K, nq)
    with Pool(8, initializer=init, initargs=(a, b)) as P:
        res = np.array(P.map(work, us, chunksize=8))
    T, M = res[:, 0], res[:, 1]
    E = np.sum(b - a)
    ng = len(a) - 1
    glen = (a[1:] - b[:-1])
    order = np.rint(np.log(glen * m) / np.log(2 + 1.0 / m)).astype(int)   # gap length L_j/m
    order_nodes = np.concatenate([np.repeat(order, nq), np.full(len(us) - ng * nq, -1)])
    print('m=%d K=%d  d_K=%.3f' % (m, K, (1 + 0.5 / m) ** (-K)))
    inside = order_nodes >= 0
    q = T[inside] / M[inside]
    print('  pointwise max T/M on gap nodes inside the hull: %.4f ; in tails: %.4f'
          % (q.max(), (T[~inside] / M[~inside]).max()))
    print('  per-order max T/M: ' + ' '.join('j%d:%.4f' % (j, (T[order_nodes == j] / M[order_nodes == j]).max())
                                            for j in range(K)))
    for p in ps:
        line = '  p=%.2f ' % p
        tot = 0.0
        for j in list(range(K)) + [-1]:
            sel = order_nodes == j
            c = np.sum(ws[sel] * (T[sel] ** p - M[sel] ** p)) / E
            r = np.sum(ws[sel] * M[sel] ** p * (T[sel] / M[sel] - 1)) / np.sum(ws[sel] * M[sel] ** p)
            tot += c
            line += ' j%s:%.3f(%.3f)' % ('T' if j < 0 else str(j), c, r)
        print(line + '  total=%.3f' % tot)
    sys.stdout.flush()


if __name__ == '__main__':
    for s in sys.argv[1:]:
        m, K = map(int, s.split(','))
        run(m, K, [1.5, 2.0, 3.0])
