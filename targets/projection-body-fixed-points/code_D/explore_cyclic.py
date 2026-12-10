"""Numerical exploration (evidence only): sign of cyclic sums of E_ij = res_D(j) - (c/4) res_L(i,j)
over random positive data, with d eliminated by (A_i) (d_i = (c - B_i)/16 - a_i) or kept free.

Usage: python3 explore_cyclic.py seed nsamples
"""
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 200000


def oth(i):
    return [x for x in range(3) if x != i]


def quantities(c, a, w, z, d):
    A = np.array([a[i] + 4 * w[i][oth(i)[0]] + 4 * w[i][oth(i)[1]] + 4 for i in range(3)])
    H = np.array([z[i] + w[oth(i)[0]][i] + w[oth(i)[1]][i] + 1 for i in range(3)])
    nu = lambda i, j: z[j] + w[i][j]
    sig = c / (4 * A)
    kap = sig - 4 * H
    return A, H, nu, sig, kap


def resid(c, a, w, z, d):
    A, H, nu, sig, kap = quantities(c, a, w, z, d)
    rA, rL, rD = {}, {}, {}
    for i in range(3):
        j, k = oth(i)
        rA[i] = 16 * (a[i] + d[i]) + 16 * (A[j] * nu(i, j) + A[k] * nu(i, k)) + 4 * A[j] * A[k] - c
        rD[i] = (sig[i] ** 2 * a[i] - 16 * (a[i] + d[i]) + 16 * sig[i] * (nu(k, i) * w[i][j] + nu(j, i) * w[i][k])
                 + 64 * nu(k, i) * nu(j, i) - c * z[i])
    for i in range(3):
        for j in range(3):
            if i != j:
                k = 3 - i - j
                rL[(i, j)] = kap[i] * w[i][j] - (d[k] + 4 * w[j][i] * nu(k, j) + 4 * z[j])
    return rA, rL, rD, A, H, sig, kap


def Bp(c, a, w, z):
    A, H, nu, sig, kap = quantities(c, a, w, z, None)
    out = np.zeros(3)
    for i in range(3):
        j, k = oth(i)
        out[i] = 16 * (A[j] * nu(i, j) + A[k] * nu(i, k)) + 4 * A[j] * A[k]
    return out


CYC1 = [(0, 1), (1, 2), (2, 0)]   # (i,j): E_ij uses (L_ij) and (D_j)
CYC2 = [(1, 0), (2, 1), (0, 2)]

stats = {'n': 0, 'neg1': 0, 'neg2': 0, 'negboth': 0, 'min1': np.inf, 'min2': np.inf}
worst = None
for t in range(N):
    sc = 10 ** rng.uniform(-3, 3)
    w = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            if i != j:
                w[i][j] = sc * 10 ** rng.uniform(-2, 2)
    a = np.array([4 * w[i][oth(i)[0]] * w[i][oth(i)[1]] * rng.uniform(0, 1) for i in range(3)]) \
        if rng.uniform() < 0.5 else 10 ** rng.uniform(-4, 1, 3)
    z = (sc ** rng.uniform(0, 2)) * 10 ** rng.uniform(-3, 2, 3)
    c0 = Bp(1.0, a, w, z) + 16 * a
    c = c0.max() * (1 + 10 ** rng.uniform(-4, 2))
    d = (c - Bp(c, a, w, z)) / 16 - a
    if np.any(d <= 0):
        continue
    rA, rL, rD, A, H, sig, kap = resid(c, a, w, z, d)
    E = {(i, j): rD[j] - (c / 4) * rL[(i, j)] for (i, j) in rL}
    s1 = sum(E[p] for p in CYC1)
    s2 = sum(E[p] for p in CYC2)
    scale = sum(abs(rD[j]) + abs(c * z[j]) + (c / 4) * (abs(kap[i] * w[i][j]) + d[3 - i - j]) for (i, j) in E)
    stats['n'] += 1
    stats['neg1'] += s1 < 0
    stats['neg2'] += s2 < 0
    stats['negboth'] += (s1 < 0) and (s2 < 0)
    stats['min1'] = min(stats['min1'], s1 / scale)
    stats['min2'] = min(stats['min2'], s2 / scale)
    if worst is None or s1 / scale < worst[0]:
        worst = (s1 / scale, c, a.tolist(), w.tolist(), z.tolist(), d.tolist(), kap.tolist())
print(stats)
print('worst', worst)
