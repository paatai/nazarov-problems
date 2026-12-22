# Curated by Paata Ivanisvili
"""Hostile audit A: bodies with the symmetries of the cube, |x_i| <= 1, sum |x_i| <= c (c = 1 ... n: from the cross-polytope to the cube; isotropic by symmetry); Monte Carlo, evidence only.
V_2 = E rho^n/h_nu^2 (h_nu = 1 or c/sqrt n), h by the greedy formula, a(u) = mean of rho^{n-1} over the great subsphere.  Tested in the cell of the certificate that contains (lambda, N): the inequality E F_cell <= V_2 - N^th - N^th E Gamma, and Theorem B_n."""
import json, numpy as np
from math import sqrt
from attack_short import Gam
rng = np.random.default_rng(5)
print('# Curated by Paata Ivanisvili')
for n in (3, 4, 5):
    D = json.load(open('../code_A/p8_short_n%d.json' % n))['cells']; th = (n - 2) / n; e4 = 4 / (n - 2) ** 2; n2, n4 = 1 / (n - 1) ** 2, 9 / ((n - 1) * (n + 1)) ** 2
    G = np.abs(rng.normal(size=(2000000, n))); G /= np.linalg.norm(G, axis=1)[:, None]; U = rng.normal(size=(1500, n)); U /= np.linalg.norm(U, axis=1)[:, None]; Z = rng.normal(size=(20000, n)); Z = np.r_[Z, Z * np.r_[-1, np.ones(n - 1)]]
    for c in [1 + (n - 1) * t for t in (0, .15, .3, .5, .7, 1)]:
        ro = lambda w: np.minimum(1 / np.abs(w).max(1), c / np.abs(w).sum(1)); r = ro(G); k = np.mean(r ** (n - 1)) ** (-1 / (n - 1)); hn = np.where(1 / G.max(1) <= c / G.sum(1), 1., c / sqrt(n)) * k; r = r * k; E = np.mean; N = E(r ** n); lam = E(r ** (n + 2)) / N; V2 = E(r ** n / hn ** 2)
        s = -np.sort(-np.abs(U), axis=1); j = int(c); hs = k * (s[:, :j].sum(1) + (s[:, j] * (c - j) if j < n else 0))
        a = np.array([np.mean((lambda w: ro(w / np.linalg.norm(w, axis=1)[:, None]) * k)(Z - np.outer(Z @ u, u)) ** (n - 1)) for u in U]); G1 = Gam(a, hs / N ** (1 / n), n); eG = E(G1); left = V2 / N ** th - 1
        cl = [x for x in D if x['cell'][0] <= lam <= x['cell'][1] and x['cell'][2] <= N <= (x['cell'][3] or 9)][0]; assert 'empty' not in cl; Nb = cl['cell'][3] or sqrt(cl['cell'][1]); B1 = cl['B1'][0]; z = cl.get('z') or [cl['near'][1], 1, cl['near'][2], 0]; N0 = cl.get('N0', 1.)
        F, Q, Y = r ** ((n - 2) / 2), r ** (n + 2) - 1, r ** (n - 1) - 1; FF = E(r ** (n - 2) + e4 * (4 * (n + 2) * (F * F - (1 + B1) * F + B1) - (2 * n + 8) * (F - z[0] * Q - z[1]) ** 2) - N0 ** th - th * N0 ** (th - 1) * (r ** n - N0) - Nb ** th * cl['C'] * (n4 * Y ** 2 + (n2 - n4) * (Y - z[2] * Q - z[3]) ** 2))
        print('n = %d, c = %.2f: lambda %.4f, N %.4f, mean of a %.4f; left %.4f, E Gamma %.4f; E F_cell %.4f <= V_2 - N^th(1 + E Gamma) = %.4f; min C(a-1)^2 - Gamma %.1e; E F - B1 = %.4f' % (n, c, lam, N, E(a), left, eG, FF, V2 - N ** th * (1 + eG), (cl['C'] * (a - 1) ** 2 - G1).min(), E(F) - B1), flush=True)
