"""Brute-force check of cascade_mc.py on a small tree: enumerate all 2^N leaves, compute
S(p) = max_a [ sum_{j=0}^{N} dens(E_{j-a}, D_j(p)) + #{j > N : tau(p) = j - a} ] directly from dyadic densities."""
import numpy as np
import cascade_mc as cm

def brute(N, c, mode='sqrt', G=8):
    i = np.arange(1, N + 1)
    w = c * np.sqrt((N - i + 1) / 2.0) if mode == 'sqrt' else c * np.ones(N)
    wq = np.maximum(np.round(w * G).astype(int), 1)
    L = 1 << N
    x = np.arange(L)
    bits = ((x[:, None] >> (N - 1 - np.arange(N))[None, :]) & 1)       # b_1..b_N (b_1 most significant)
    mu = (bits * 2 - 1) @ wq
    tau = np.floor(mu / G + 0.5).astype(int)
    tmin, tmax = tau.min(), tau.max(); T = tmax - tmin + 1
    onehot = np.zeros((L, T)); onehot[x, tau - tmin] = 1
    dens = [np.repeat(onehot.reshape(1 << j, L >> j, T).mean(axis=1), L >> j, axis=0) for j in range(N + 1)]
    best = np.zeros(L)
    for a in range(-tmax - 2, N - tmin + 3):
        Y = np.zeros(L)
        for j in range(N + 1):
            t = j - a - tmin
            if 0 <= t < T:
                Y += dens[j][:, t]
        Y += (tau + a > N).astype(float)
        best = np.maximum(best, Y)
    return best.mean()

for N, c in [(8, 1.0), (10, 0.5), (10, 2.0)]:
    b = brute(N, c)
    mc = cm.run(N, c, 4000, seed=1)
    print(N, c, 'brute mean S =', round(b, 4), ' MC =', round(mc.mean(), 4), '+-', round(mc.std() / np.sqrt(len(mc)), 4))
