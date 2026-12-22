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
    """Explicit family without (ii).  K blocks; in each block a chain Q_0 > Q_1 > ... > Q_N in S, |Q_{j+1}| = |Q_j|/4,
    constant average, rho_{Q_j} = 4^{N-j}; the other 3/4 of the mass of every cube goes to a first cube of the next block
    (measure 1/4, average 3 times larger).  v sits at the ends of the chains: v(Q_j) = |Q_j|/(u_{Q_j} rho_{Q_j}).
    Carleson sum per block = (N+1)4^-N u(R) (up to the mass 4^-N lost at the chain ends), int H^2 v per block >= (N+1)^2 4^-N u(R)."""
    print('N   K=4^N/(N+1)   Carleson constant   testing constant')
    for N in range(1, 11):
        # masses by exact recursion: start[k] = u-mass of the first cubes of block k
        K = max(1, int(4 ** N / (N + 1)))
        m, car, tes, sprev = 1.0, 0.0, 0.0, 0.0
        lam = 1.0
        for k in range(min(K, 200000)):
            car += m * (N + 1) * 4.0 ** (-N)
            # partial sum at the end of the chain >= (N+1) lam (previous blocks ignored); v-mass = 4^-N |Q_0| / lam
            tes += ((N + 1)) ** 2 * m * 4.0 ** (-N)
            m *= 1 - 4.0 ** (-(N + 1))
        print('%2d  %8d   %.4f   %.4f' % (N, K, car, tes))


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
