"""(d) Lemmas 3 and 6, Theorem 5(b): sizes of gaps and of F_N; (e) growth of H_A for the test waves."""
import numpy as np
from numpy.polynomial import polynomial as P
from jacobi_lib import *

rng = np.random.default_rng(11)


def edges(p, q):
    """E_-, gaps, E_+ from the two Bloch matrices (independent of the discriminant)"""
    N = len(q)
    ev = []
    for s in (1.0, -1.0):
        M = np.diag(np.asarray(q, float))
        for i in range(N):                      # p[i] joins i-1 and i
            f = s if i == 0 else 1.0
            M[i, (i - 1) % N] += p[i] * f
            M[(i - 1) % N, i] += p[i] * f
            if N == 1:
                pass
        if N == 1:
            M = np.array([[q[0] + 2 * s * p[0]]])
        ev.append(np.linalg.eigvalsh(M))
    e = np.sort(np.concatenate(ev))
    return e


def Q(mult, p, q):
    N = len(q)
    e = edges(p, q)
    Em, Ep = e[0], e[-1]
    val = abs(Ep - 2) ** (mult[0] + 2) + abs(Em + 2) ** (mult[N] + 2)
    for l in range(1, N):
        # gaps are ordered from the right: l = 1 is the gap next to E_+
        b, a = e[-1 - (2 * l - 1)], e[-1 - 2 * l]
        x = 2 * np.cos(np.pi * l / N)
        g = b - a
        d = 0.0 if a <= x <= b else min(abs(x - a), abs(x - b))
        val += g * g * (g + d) ** mult[l]
    return val


print('(d1) ratio F_N(Y)/Q(Y) for random Y near the free matrix, several scales and multiplicities')
for N, mult in ((1, (2, 4)), (2, (2, 4, 2)), (2, (2, 2, 2)), (2, (0, 4, 0)), (3, (2, 0, 4, 2)), (3, (2, 2, 2, 2)), (4, (0, 2, 4, 0, 2))):
    A = weight([(2 * np.cos(np.pi * l / N), m) for l, m in enumerate(mult)])
    for eps in (0.1, 0.03, 0.01):
        r = []
        for _ in range(300):
            # anisotropic directions, so that single gaps are much shorter than others
            sc = 10 ** rng.uniform(-2, 0, 2)
            p = 1 + eps * sc[0] * rng.normal(size=N)
            q = eps * sc[1] * rng.normal(size=N)
            F, q0 = F_period(A, p, q), Q(mult, p, q)
            if q0 > 1e-11:
                r.append(F / q0)
        print(f'N={N} mult={mult} eps={eps}: samples {len(r)}, min {min(r):.4f}, max {max(r):.4f}')

print('(d2) Lemma 6: waves x_j = h cos(pi l j/N); g_l/(2h), other gaps/h^2, (E_+-2)/h^2, (E_-+2)/h^2')
for N in (2, 3, 4, 5):
    for l in range(0, N + 1):
        for h in (0.02,):
            x = lambda j: h * np.cos(np.pi * l * j / N)
            p = np.array([1 + x(2 * n) / 2 for n in range(1, N + 1)])
            q = np.array([x(2 * n + 1) for n in range(1, N + 1)])
            e = edges(p, q)
            gaps = [(e[-2 * i] - e[-1 - 2 * i]) for i in range(1, N)]
            s = f'N={N} l={l}: '
            s += f'E_+-2 = {(e[-1] - 2) / h:.4f} h, E_-+2 = {(e[0] + 2) / h:.4f} h, gaps/h = ' + ' '.join(f'{g / h:.4f}' for g in gaps)
            print(s)

print('(d3) Theorem 5(b), first order: g_i = 4|xi_i|, E_+-2 = 2 xi_0, E_-+2 = -2 xi_N')
for N in (2, 3, 4):
    eps = 1e-5
    dp, dq = rng.normal(size=N), rng.normal(size=N)
    p, q = 1 + eps * dp, eps * dq
    X = np.zeros(2 * N)
    for n in range(1, N + 1):
        X[(2 * n) % (2 * N)] = 2 * eps * dp[n - 1]
        X[(2 * n + 1) % (2 * N)] = eps * dq[n - 1]
    xi = np.fft.fft(X) / (2 * N)
    e = edges(p, q)
    gaps = [(e[-2 * i] - e[-1 - 2 * i]) for i in range(1, N)]
    print(N, 'edges', (e[-1] - 2) / eps, 2 * xi[0].real / eps, (e[0] + 2) / eps, -2 * xi[N].real / eps,
          'gaps', np.round(np.array(gaps) / eps, 5), np.round(4 * abs(xi[1:N]) / eps, 5))
