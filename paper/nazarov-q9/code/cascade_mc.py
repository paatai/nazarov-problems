"""Monte Carlo for the dyadic-model quantity S(p) = max_a sum_{j>=0} dens({tau = j - a}, D_j(p)) on [0,1)
(equation (2.1) of the paper), for weighted digit-sum labellings tau(x) = round(sum_i w_i eps_i(x)), eps_i = 2 b_i - 1
(b_i binary digits).  The mean over random p estimates the integral of S over [0,1) (Section 9, Table 1).
Exact up to weight discretisation (grid 1/G).
Usage: python3 cascade_mc.py N c npaths [mode]   mode: sqrt (w_i = c*sqrt((N-i+1)/2)), const (w_i = c)
"""
import numpy as np, sys

def run(N, c, npaths, mode='sqrt', G=8, seed=0):
    rng = np.random.default_rng(seed)
    i = np.arange(1, N + 1)
    if mode == 'sqrt':
        w = c * np.sqrt((N - i + 1) / 2.0)
    elif mode == 'const':
        w = c * np.ones(N)
    else:
        raise ValueError
    wq = np.maximum(np.round(w * G).astype(int), 1)          # weights in units of 1/G
    # distributions of R_j = sum_{i>j} wq_i eps_i (in grid units), j = N..0 (offset representation)
    span = int(wq.sum())
    dists = [None] * (N + 1)
    cur = np.zeros(1); cur[0] = 1.0; off = 0                  # support [-off, off]
    dists[N] = (cur.copy(), off)
    for j in range(N - 1, -1, -1):
        s = wq[j]                                             # weight of eps_{j+1}
        new = np.zeros(len(cur) + 2 * s)
        new[:len(cur)] += 0.5 * cur
        new[2 * s:] += 0.5 * cur
        off += s
        # truncate negligible tails
        cs = np.cumsum(new)
        lo = np.searchsorted(cs, 1e-12); hi = np.searchsorted(cs, 1 - 1e-12)
        lo = min(lo, off); hi = max(hi, off)
        lo = max(0, min(lo, len(new) - 1)); hi = min(len(new) - 1, hi)
        sym = max(off - lo, hi - off)
        a0, a1 = max(0, off - sym), min(len(new), off + sym + 1)
        new = new[a0:a1]; off = off - a0
        cur = new
        dists[j] = (cur.copy(), off)
    # label distributions: rho_j(t) = P[mu_j + R_j in [t-1/2, t+1/2)], mu_j in grid units
    Ss = np.zeros(npaths)
    for pth in range(npaths):
        eps = rng.integers(0, 2, N) * 2 - 1
        mu = np.concatenate([[0], np.cumsum(wq * eps)])        # mu_j, j = 0..N (grid units)
        tau = int(np.floor(mu[N] / G + 0.5))
        Tmin = -span // G - 2; Tmax = span // G + 2
        # beta indexed by a in [amin, amax]
        amin = -Tmax - 1; amax = N - Tmin + 1
        beta = np.zeros(amax - amin + 1)
        for j in range(N + 1):
            d, o = dists[j]
            # values (grid units): mu_j + k - o, k = 0..len(d)-1 ; label t = floor(v/G + 1/2)
            v0 = mu[j] - o
            vals = v0 + np.arange(len(d))
            t = np.floor(vals / G + 0.5).astype(int)
            tmin = t[0]
            rho = np.bincount(t - tmin, weights=d)
            # a = j - t  -> index a - amin
            ts = tmin + np.arange(len(rho))
            idx = (j - ts) - amin
            beta[idx] += rho
        # levels j > N: rho_j = delta_tau, contributes 1 to every a with j - a = tau for some j > N, i.e. a > N - tau
        aa = np.arange(amin, amax + 1)
        beta[aa > N - tau] += 1.0
        Ss[pth] = beta.max()
    return Ss

if __name__ == '__main__':
    N = int(sys.argv[1]); c = float(sys.argv[2]); npaths = int(sys.argv[3])
    mode = sys.argv[4] if len(sys.argv) > 4 else 'sqrt'
    S = run(N, c, npaths, mode)
    print(f'N={N} c={c} mode={mode} paths={npaths}: mean S={S.mean():.4f} +- {S.std()/np.sqrt(len(S)):.4f}, '
          f'median={np.median(S):.3f}, p90={np.quantile(S,0.9):.3f}, max={S.max():.3f}, '
          f'P(S>2)={np.mean(S>2):.3f}, P(S>2.5)={np.mean(S>2.5):.3f}')
