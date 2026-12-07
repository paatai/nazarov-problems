"""Search for configurations with many maxima: log-energy minimisers (elliptic Fekete points) and
perturbations; report M versus the bound 2N-4 and total count versus 5N-10."""
import numpy as np
from crit import *

def fekete(N, rng, iters=4000, lr=0.02):
    a = random_config(N, rng)
    for _ in range(iters):
        d = a[:, None, :] - a[None, :, :]
        r2 = np.sum(d * d, 2) + np.eye(N)
        F = np.sum(d / r2[:, :, None], 1)
        F -= a * np.sum(a * F, 1)[:, None]
        a = a + lr * F / N
        a /= np.linalg.norm(a, axis=1)[:, None]
    return a

def count(a, ngrid=6000):
    B = crit_newton(a, ngrid)
    M = sum(1 for x, ev in B if ev[1] < 0)
    S = sum(1 for x, ev in B if ev[0] < 0 < ev[1])
    return M, S, len(B)

rng = np.random.default_rng(7)
for N in range(4, 21):
    best = None
    for rep in range(3):
        a = fekete(N, rng)
        M, S, C = count(a)
        ph = (S - M == N - 2)
        if best is None or M > best[0]:
            best = (M, S, C, ph)
        # perturbations
        for k in range(4):
            b = a + 0.03 * rng.standard_normal(a.shape)
            b /= np.linalg.norm(b, axis=1)[:, None]
            M2, S2, C2 = count(b)
            if M2 > 2 * N - 4 and S2 - M2 == N - 2:
                print('VIOLATION', N, M2, S2, flush=True)
                np.save('/tmp/ss_host/violation_%d.npy' % N, b)
            if M2 > best[0] and S2 - M2 == N - 2:
                best = (M2, S2, C2, True)
    print('N=%2d  best M=%2d  (2N-4=%2d)  S=%2d  #crit=%2d (5N-10=%2d)  PH=%s' % (N, best[0], 2 * N - 4, best[1], best[2], 5 * N - 10, best[3]), flush=True)
