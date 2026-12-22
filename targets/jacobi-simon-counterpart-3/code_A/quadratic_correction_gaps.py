"""N-periodic J with dj = h cos(theta j + tau) - Q, theta = pi l/N ; check the gaps at the noncritical energies: O(h^3) with Q, O(h^2) without"""
import numpy as np
def edges(p, q):
    N = len(q)
    out = []
    for eps in (1, -1):
        M = np.diag(q).astype(float)
        if N == 1:
            M = np.array([[q[0] + 2 * eps * p[0]]])
        else:
            for n in range(1, N):
                M[n, n - 1] += p[n]; M[n - 1, n] += p[n]
            M[0, N - 1] += eps * p[0]; M[N - 1, 0] += eps * p[0]
        out.append(np.linalg.eigvalsh(M))
    return np.sort(np.concatenate(out))
def J_from_x(x, N):
    p = np.array([1 + x[2 * n] / 2 for n in range(N)]); q = np.array([x[2 * n + 1] for n in range(N)])
    return p, q
def test(N, l, tau, corr):
    th = np.pi * l / N; x0 = 2 * np.cos(th)
    res = []
    for h in (0.04, 0.02, 0.01):
        j = np.arange(0, 2 * N)
        y = lambda j: h * np.cos(th * j + tau)
        u = (y(j - 1) - y(j + 1)) / (4 - x0 ** 2)
        Q = np.where(j % 2 == 0, (1 + x0 ** 2 / 4) * u ** 2, x0 * u ** 2)
        x = y(j) - (Q if corr else 0)
        e = edges(*J_from_x(x, N))
        gaps = e[2:-1:2] - e[1:-2:2]     # gaps at 2cos(pi k/N), k = N-1..1
        res.append(np.concatenate([[e[0] + 2], gaps, [e[-1] - 2]]))
    res = np.abs(np.array(res))
    rate = np.log2(res[:-1] / np.maximum(res[1:], 1e-300))
    k = np.arange(N, -1, -1)
    return k, res[-1], rate[-1]
for (N, l, tau) in [(5, 1, 0.3), (5, 2, 0.7), (7, 2, 0.4), (7, 3, 1.1), (8, 3, 0.2), (4, 1, 0.5), (3, 1, 0.6), (3, 2, 0.9), (6, 2, 0.35)]:
    for corr in (False, True):
        k, g, r = test(N, l, tau, corr)
        print(N, l, 'with Q' if corr else 'no Q  ', ' '.join('k=%d:%.1f(%.0e)' % (kk, rr, gg) for kk, gg, rr in zip(k, g, r)))
