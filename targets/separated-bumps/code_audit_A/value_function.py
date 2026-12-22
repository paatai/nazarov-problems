# Curated by Paata Ivanisvili
# Hostile audit A.  The core inequality of Sections 4-5 of constructor_A.md (p = 2) in its abstract form:
#
#   int_R H^2 v  <=  kappa * sum_{Q in S_R} u(Q)/rho_Q  +  C(kappa) u(R)                     (*)
#
# for every 1/2-sparse tree and every rho with   (i) u_Q v_Q <= 1/rho_Q, rho_Q >= 1   and
#   (ii) sum_{Q'} u(Q') rho_{Q'} <= u(Q) rho_Q  (superadditivity of |Q| A_Q(u), Lemma 4.1(a)).
# The supremum over ALL trees is computed by value iteration.  Normalisation of a cube: u_Q = 1, |Q| = 1,
# state (rho, sigma, beta), sigma = (partial sum above Q)/u_Q, beta = u_Q v_Q in [0,1/rho].
# With g = (int_Q H^2 v - sigma^2 v(Q) - kappa sum u/rho)/u(Q):
#   g(rho,sigma,beta) = -kappa/rho + (2 sigma+1) beta + sup sum_i th_i x_i g(rho_i,(sigma+1)/x_i,beta_i)
#   subject to sum th_i <= 1/2, sum th_i x_i <= 1, sum th_i x_i (rho_i-1) <= rho-1  [only with (ii)],
#              sum th_i beta_i/x_i <= beta.
# If (ii) is dropped (only the Carleson packing of the u(Q)/rho_Q is used, as in all proofs before 2026),
# the supremum is infinite for every kappa: see also carleson_only() below for an explicit example.
# usage: nice -n 10 python3 value_function.py kappa iterations [with|without]
import sys
import time
import numpy as np
from scipy.optimize import linprog


def run(kappa, iters, superadd, Nr=9, tmax=1e9):
    lr = np.arange(0, Nr + 1)                       # rho = 2^lr
    rho = 2.0 ** lr
    sig = np.concatenate([[0.0], 2.0 ** np.arange(-2, 6.01, 1.0)])      # sigma grid (linear interpolation, linear extrapolation)
    lb = np.arange(0, 11, 1.0)                      # beta = 2^-lb / rho
    X = 2.0 ** np.arange(-1.0, 3.01, 0.5)           # averages of the children relative to the parent
    nr, ns, nb = len(rho), len(sig), len(lb)
    R, B = np.meshgrid(rho, 2.0 ** (-lb), indexing='ij')
    beta = B / R
    g = np.stack([-kappa / R + (2 * s + 1) * beta for s in sig], axis=1)     # (rho, sigma, beta)
    base = g.copy()
    t0 = time.time()
    hist = []
    # child types
    ri, xi, bi = np.meshgrid(np.arange(nr), np.arange(len(X)), np.arange(nb), indexing='ij')
    ri, xi, bi = ri.ravel(), xi.ravel(), bi.ravel()
    x, rc, bc = X[xi], rho[ri], 2.0 ** (-lb[bi]) / rho[ri]
    rows = [np.ones_like(x), x, bc / x]
    if superadd:
        rows.insert(2, x * (rc - 1))
    Aub = np.array(rows)
    for it in range(iters):
        new = np.empty_like(g)
        for k, s in enumerate(sig):
            sc = (s + 1) / x
            # interpolate g in sigma (g is convex and increasing in sigma; linear interpolation is an upper bound inside the grid)
            j = np.clip(np.searchsorted(sig, sc, side='right') - 1, 0, ns - 2)
            w = (sc - sig[j]) / (sig[j + 1] - sig[j])
            val = (1 - w) * g[ri, j, bi] + w * g[ri, j + 1, bi]
            c = -(x * val)
            keep = c < -1e-13
            if not keep.any():
                new[:, k, :] = base[:, k, :]
                continue
            A = Aub[:, keep]
            cc = c[keep]
            for a in range(nr):
                for b in range(nb):
                    rhs = [0.5, 1.0, beta[a, b]] if not superadd else [0.5, 1.0, rho[a] - 1, beta[a, b]]
                    r = linprog(cc, A_ub=A, b_ub=rhs, bounds=(0, None), method='highs')
                    new[a, k, b] = base[a, k, b] + max(0.0, -r.fun)
        d = np.abs(new - g).max()
        g = new
        top = g[:, 0, :].max(axis=1)
        hist.append(top.max())
        print('it %2d  sup_beta g(rho=2^j, sigma=0):' % (it + 1), np.round(top, 4), ' change %.2e  (%.0f s)' % (d, time.time() - t0), flush=True)
        if d < 1e-7 or time.time() - t0 > tmax:
            break
    return hist


def carleson_only():
    """Explicit family without (ii), computed exactly.  K blocks.  First cube of a block: Q_0, |Q_0| = 1, average 1 (normalised).
    Chain Q_0 > Q_1 > ... > Q_N in S, |Q_j| = 4^-j, average 1, rho_{Q_j} = 4^{N-j}.  Every Q_j contains one first cube of the
    next block: measure |Q_j|/4, average 3 (so S is 1/2-sparse and the mass is conserved for j < N).
    v: mass e = (8/9) 4^-N on Q_N outside S.  Then v(Q_j) <= 4^-N = |Q_j|/(u_{Q_j} rho_{Q_j}) for every cube of S.
    a, b, c = v(Q_0), int H v, int H^2 v, d = Carleson sum of the first cube of a block, by recursion from the last block."""
    print(' N        K   max_Q u_Q v_Q rho_Q   Carleson const. (sup over all Q in S)   testing const.   testing/(N+1)   superadd. defect')
    for N in range(1, 12):
        K = max(1, int(4 ** N / (N + 1)))
        e = 8 / 9 * 4.0 ** (-N)
        a = b = c = d = 0.0
        jj = np.arange(N + 1)
        mu = 4.0 ** (-jj) / 4
        s = jj + 1.0
        S0, S1, S2 = mu.sum(), (s * mu).sum(), (s ** 2 * mu).sum()
        worst = dmax = 0.0
        for k in range(K):
            vj = e + np.cumsum((mu * a / 3)[::-1])[::-1]
            worst = max(worst, vj.max() * 4.0 ** N)
            dj = ((N - jj + 1) * 4.0 ** (-(N - jj)) + 3 * np.cumsum(mu[::-1])[::-1] * 4.0 ** jj * d)
            dmax = max(dmax, dj.max())
            a, b, c, d = (e + S0 * a / 3, (N + 1) * e + S1 * a / 3 + S0 * b,
                          (N + 1) ** 2 * e + S2 * a / 3 + 2 * S1 * b + 3 * S0 * c, dj[0])
        print('%2d  %7d   %.6f             %.4f                          %10.4f       %.4f       %.3g'
              % (N, K, worst, dmax, c, c / (N + 1), 0.75 * 4.0 ** N))


if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] == 'carleson':
        carleson_only()
    else:
        kappa = float(sys.argv[1])
        iters = int(sys.argv[2])
        sup = (len(sys.argv) < 4) or sys.argv[3] == 'with'
        Nr = int(sys.argv[4]) if len(sys.argv) > 4 else 9
        print('kappa = %g, superadditivity (ii): %s, rho <= 2^%d' % (kappa, sup, Nr))
        run(kappa, iters, sup, Nr)
