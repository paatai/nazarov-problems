"""Dual / disjoint-input quantity in the dyadic model.

For a labelling tau: leaves -> Z (partition E_t = {tau = t} of [0,1)), define
    Y_n(x) = sum_{j=0}^{D} dens(E_{j-n}, D_j(x)),   S(x) = max_n Y_n(x).
(= fancy maximal function of the disjoint characteristic functions 1_{E_t}, offset t.)
Each fixed n gives a Carleson sum (exp-integrable).  We search for labellings making S large.
"""
import numpy as np, sys


def S_of(tau, D):
    N = 1 << D
    tmin, tmax = tau.min(), tau.max()
    T = tmax - tmin + 1
    lab = tau - tmin
    # hist[j][q, t] = fraction of label t in level-j node q
    Ys = {}
    onehot = np.zeros((N, T)); onehot[np.arange(N), lab] = 1.0
    dens_levels = []
    for j in range(D + 1):
        h = onehot.reshape(1 << j, N >> j, T).mean(axis=1)  # (2^j, T)
        dens_levels.append(np.repeat(h, N >> j, axis=0))    # (N, T)
    # Y_n(x) = sum_j dens_j(x, label j - n - tmin)
    nmin, nmax = -tmax - 1, D - tmin + 1
    best = np.zeros(N)
    allY = []
    for n in range(nmin, nmax + 1):
        Y = np.zeros(N)
        for j in range(D + 1):
            t = j - n - tmin
            if 0 <= t < T:
                Y += dens_levels[j][:, t]
        allY.append(Y)
        best = np.maximum(best, Y)
    return best, np.array(allY)


def stats(S):
    return dict(mean=S.mean(), m2=np.sqrt((S ** 2).mean()), p90=np.quantile(S, 0.9), max=S.max(),
                tail2=np.mean(np.maximum(S - 2, 0)), tail3=np.mean(np.maximum(S - 3, 0)))


def local_search(D, T, obj, iters, rng, tau=None):
    N = 1 << D
    if tau is None:
        tau = rng.integers(0, T, N)
    S, _ = S_of(tau, D)
    cur = obj(S)
    for it in range(iters):
        t2 = tau.copy()
        # move: relabel a random dyadic block (size 2^k) by a constant shift or random value
        k = rng.integers(0, D - 1)
        q = rng.integers(0, N >> k)
        blk = slice(q << k, (q + 1) << k)
        if rng.random() < 0.5:
            t2[blk] = rng.integers(0, T)
        else:
            t2[blk] = np.clip(t2[blk] + rng.choice([-1, 1]), 0, T - 1)
        S2, _ = S_of(t2, D)
        v = obj(S2)
        if v >= cur:
            tau, cur = t2, v
    return tau, cur


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    for D in [6, 8, 10]:
        N = 1 << D
        x = np.arange(N)
        cands = {
            'const': np.zeros(N, int),
            'dist0': np.array([D - int(v).bit_length() for v in x]),
            'popcount': np.array([bin(v).count('1') for v in x]),
            'random': rng.integers(0, D, N),
            'trailing0': np.array([(int(v) & -int(v)).bit_length() - 1 if v else D for v in x]),
        }
        for name, tau in cands.items():
            S, _ = S_of(tau, D)
            st = stats(S)
            print(f'D={D} {name:9s} ' + ' '.join(f'{k}={v:.3f}' for k, v in st.items()))
        obj = lambda S: np.mean(S ** 2)
        tau, v = local_search(D, D, obj, 3000 if D <= 8 else 1500, rng)
        S, _ = S_of(tau, D)
        print(f'D={D} LOCALSEARCH(E S^2) ' + ' '.join(f'{k}={v:.3f}' for k, v in stats(S).items()), flush=True)
