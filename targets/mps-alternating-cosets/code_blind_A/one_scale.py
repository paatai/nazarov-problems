"""Curated by Paata Ivanisvili
Lemma 1 at one scale: one or two junctions near the block [N,2N), gaps 1+beta, all residues of beta, several phase patterns.
The auxiliary points are -N/2, -3N/4, -N, ... (M of them) instead of points in [-4N,-2N]; this gives better constants.
Printed: sqrt(N)||F||_2, ||F||_inf (grid), and the largest error of the interpolation, tested by quadrature at all frequencies of the set in [N/8,8N)."""
import numpy as np, sys
from lib import *
rng = np.random.default_rng(1)


def run(N, junc, M=8, m=0, pat='rand', K=None, thr=.25):
    K = K or 64 * N; cos0 = 0.; pts = []; p = cos0
    for al, be in junc:                                                    # junction = first element >= al of the coset p+be
        q = p + be + np.ceil(al - p - be); pts.append((q, be)); p = q
    base = cos0; nus = [(base - (a - 1) / 4 + np.round(-N * (1 + a) / 4), .25) for a in range(M, 0, -1)]
    allp = nus + pts; xi = [q for q, _ in allp]; b = [q for _, q in allp]; ex = [l for l, (q, be) in enumerate(allp) if q > 0 and (be > thr or not N / 2 <= q <= 4 * N)]
    f = S(xi, b, ex, m); lam = []; st = [base] + [q for q, _ in pts]; en = [q - 1 - be for q, be in pts] + [8. * N]
    for a, e in zip(st, en): lam += list(np.arange(a, e + 1e-6))
    lam = np.array([v for v in lam if N / 8 <= v < 8 * N]); mu = lam[(lam >= N) & (lam < 2 * N)]
    u = {'rand': np.exp(2j * np.pi * rng.random(len(mu))), 'one': np.ones(len(mu)), 'alt': (-1.) ** np.arange(len(mu)), 'altj': np.exp(1j * np.pi * mu)}[pat]
    tau = .1234567; x, E = interpolate(f, mu, u / mu, tau, K); G = 4 * K; t, F = synth(E, tau, K, G)
    n2 = np.sqrt((abs(E) ** 2).sum()); test = lam[rng.choice(len(lam), min(len(lam), 60), replace=False)]
    err = max(abs((F * np.exp(2j * np.pi * v * t)).mean() - (u[np.argmin(abs(mu - v))] / v if N <= v < 2 * N else 0)) * v for v in test)
    return np.sqrt(N) * n2, abs(F).max(), err


if __name__ == '__main__':
    for be in (.5, .25, .26, .75, .95, .05):
        for pat in ('rand', 'one', 'alt', 'altj'):
            print(f'beta={be:4.2f} {pat:5s}', '  '.join('N=%5d: %6.3f %6.3f (%.0e)' % ((N,) + run(N, [(1.4 * N, be)], pat=pat)) for N in (64, 256, 1024, 4096)), flush=True)
    print('two junctions at 1.2N, 1.7N, and far junctions at N/8, N/4, 5N, 7N (gaps 3/2)')
    for pat in ('rand', 'one', 'alt', 'altj'):
        print(f'{pat:5s}', '  '.join('N=%5d: %6.3f %6.3f (%.0e)' % ((N,) + run(N, [(N / 8, .5), (N / 4, .5), (1.2 * N, .5), (1.7 * N, .5), (5 * N, .5), (7 * N, .5)], M=20, pat=pat)) for N in (64, 256, 1024, 4096)), flush=True)
