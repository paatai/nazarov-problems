"""Sanity check of the phase ("block") construction of constructor_A.md, section 4, with exact label laws.
Digits b_1 b_2 ... of p; phase k has n_k = s_k^2 digits of weight u_k = 2 s_k; then L digits of weight 1.
tau(p) = sum_i w_i b_i.  rho_j = law of mu_j + R_j,  R_j = sum_{i>j} w_i b_i  (exact pmf by convolution).
Reports S(p) = max_a sum_{j>=0} rho_j(j - a) (local dual = fancy maximal function of 1_{E_t}, offsets t), and per
phase: occupation gained by the diagonal that is central at the phase start, and the frequency of 'success'
(|y| <= eps*n_{k+1} at the next phase start, y = relative position j - a - mu_j - E R_j).
Usage: python3 block_mc.py s1 r m L npaths
"""
import numpy as np, sys

def build(s_list, L):
    w = []
    for s in s_list:
        w += [2 * s] * (s * s)
    w += [1] * L
    return np.array(w, dtype=np.int64)

def pmfs(w):
    D = len(w)
    out = [None] * (D + 1)
    cur = np.array([1.0]); lo = 0                       # pmf of R_D = 0
    out[D] = (cur, lo)
    for j in range(D - 1, -1, -1):
        s = int(w[j])                                    # weight of digit j+1 (0-based w[j])
        new = np.zeros(len(cur) + s)
        new[:len(cur)] += 0.5 * cur
        new[s:] += 0.5 * cur
        cs = np.cumsum(new)
        a = np.searchsorted(cs, 1e-13); b = np.searchsorted(cs, 1 - 1e-13) + 1
        cur = new[a:b]; lo = lo + a
        out[j] = (cur.astype(np.float64), lo)
    return out

def main():
    s1, r, m, L, npaths = map(int, sys.argv[1:6])
    s_list = [s1 // r ** k for k in range(m)]
    n_list = [s * s for s in s_list]
    w = build(s_list, L)
    D = len(w)
    P = pmfs(w)
    ER = np.concatenate([np.cumsum(w[::-1])[::-1] / 2.0, [0.0]])  # E R_j, j=0..D
    starts = np.concatenate([[0], np.cumsum(n_list)])
    rng = np.random.default_rng(0)
    eps = 0.1
    Ss, occ, succ = [], np.zeros(m), np.zeros(m)
    for _ in range(npaths):
        b = rng.integers(0, 2, D)
        mu = np.concatenate([[0], np.cumsum(w * b)])
        tmax = int(w.sum())
        amin, amax = -tmax - 1, D + 1
        beta = np.zeros(amax - amin + 1)
        for j in range(D + 1):
            d, lo = P[j]
            t = mu[j] + lo + np.arange(len(d))           # labels
            beta[(j - t) - amin] += d
        Ss.append(beta.max())
        for k in range(m):
            J = starts[k]
            a = int(round(J - mu[J] - ER[J]))            # central diagonal at phase start
            o = 0.0
            for j in range(J, starts[k + 1]):
                d, lo = P[j]
                z = j - a - mu[j]
                if lo <= z < lo + len(d):
                    o += d[z - lo]
            occ[k] += o
            J2 = starts[k + 1]
            nxt = n_list[k + 1] if k + 1 < m else max(1, int(np.sqrt(L)))
            y = J2 - a - mu[J2] - ER[J2]
            succ[k] += abs(y) <= eps * nxt
    Ss = np.array(Ss)
    print(f's={s_list} L={L} depth={D} paths={npaths}: mean S={Ss.mean():.3f}, median={np.median(Ss):.3f}, '
          f'max={Ss.max():.3f}; per-phase mean occupation of central diagonal={np.round(occ/npaths,3)}, '
          f'success freq={np.round(succ/npaths,4)}')

if __name__ == '__main__':
    main()
