# Curated by Paata Ivanisvili
"""Attempt to violate Corollary 10 / Theorem 7: minimise rho(a) = int_{|t|<=1/2} |sum a_j e(l_j t)| dt / sum |a_j|/j over complex a, for 1-separated sets of
locally sub-critical density, and for comparison for critical sets (two blocks, dyadic chains).  Alternating scheme: for fixed phases u the problem
min int|f| subject to Re sum conj(u_j) a_j/j = 1 is convex; it is solved approximately by reweighted least squares, then u is updated.
Every printed value is the exact ratio of an explicit vector a (up to quadrature), i.e. an upper bound for the infimum.  Evidence only."""
import sys
import numpy as np


def ratio_min(lam, starts=6, outer=25, inner=6, seed=0):
    N = len(lam); lam = lam - (lam[0] + lam[-1]) / 2; w = 1 / np.arange(1, N + 1)
    M = int(max(400, 6 * (lam[-1] - lam[0]))); x, g = np.polynomial.legendre.leggauss(40); K = M // 40 + 1
    ed = np.linspace(-.5, .5, K + 1); t = (ed[:-1, None] + (x + 1) / 2 / K).ravel(); q = np.tile(g / 2 / K, K)
    E = np.exp(2j * np.pi * np.outer(t, lam)); rng = np.random.default_rng(seed); best = 9.
    for s in range(starts):
        u = [np.ones(N, complex), (-1.) ** np.arange(N) + 0j, np.exp(1j * np.pi * np.log(np.arange(1, N + 1)))][s] if s < 3 else np.exp(2j * np.pi * rng.random(N))
        a = u * w; last = 9.
        for it in range(outer):
            for _ in range(inner):                                  # reweighted least squares for fixed phases
                f = np.abs(E @ a); W = q / np.maximum(f, 1e-4 * f.max() * .7 ** it + 1e-12)
                H = (E.conj().T * W) @ E; H[np.diag_indices(N)] += 1e-12 * np.trace(H).real / N
                a = np.linalg.solve(H, u * w); a /= (np.conj(u) * a * w).sum().real
            r = (q * np.abs(E @ a)).sum() / (np.abs(a) * w).sum(); best = min(best, r)
            u = np.where(np.abs(a) > 0, a / np.maximum(np.abs(a), 1e-300), 1)
            if last - r < 1e-5 * r and it > 5:
                break
            last = r
    return best


def gaps(pat, N):
    return np.cumsum(np.concatenate([[0.], np.resize(pat, N - 1)]))


def dyadic(shift, imax):
    return np.concatenate([np.arange(2 ** i, 2 ** (i + 1) - 1) + shift * (i % 2) for i in range(1, imax + 1)])


if __name__ == '__main__':
    Ns = [int(v) for v in sys.argv[1:]] or [16, 32, 64, 128]; rng = np.random.default_rng(5)
    fam = {'integers': lambda N: np.arange(N) * 1., 'gaps 1,1,1,3/2 (density .889)': lambda N: gaps([1, 1, 1, 1.5], N), 'gaps 1 (x7), 3/2 (density .941)': lambda N: gaps([1.] * 7 + [1.5], N),
           'gaps 1,2 (density .667)': lambda N: gaps([1, 2], N), 'random 1+(prob 1/4)*U(0,1)': lambda N: np.cumsum(1 + (rng.random(N) < .25) * rng.random(N)),
           'two blocks, shift 1/2 (critical)': lambda N: np.concatenate([np.arange(N // 2), np.arange(N // 2) + N // 2 + .5])}
    for name, F in fam.items():
        print("%-36s" % name, "  ".join("N=%d: %.4f" % (N, ratio_min(F(N))) for N in Ns), flush=True)
    print("%-36s" % 'dyadic chain, shift 1/2 (critical)', "  ".join("N=%d: %.4f" % (len(dyadic(.5, m)), ratio_min(dyadic(.5, m))) for m in (3, 4, 5, 6)), flush=True)
