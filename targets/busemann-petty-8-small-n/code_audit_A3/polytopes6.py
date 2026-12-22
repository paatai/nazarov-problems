# Curated by Paata Ivanisvili
"""Hostile audit A3: polytopes in R^6 with the symmetries of the cube, |x_i| <= 1, sum |x_i| <= c (c = 1 ... 6: from the cross-polytope to the cube; isotropic by symmetry), Monte Carlo, evidence only.
In the cell of the certificate file that contains (lambda, N): (H), E Psi >= D_1, v(1+E M-E gamma) <= 1+D_T and the opposite of Proposition 3.  usage: polytopes6.py certificates.json output_of_verify6"""
import sys, json, re, numpy as np
from math import sqrt, log
from attack6 import chi, Gam, MN, YN
rng = np.random.default_rng(8); n = 6; D = json.load(open(sys.argv[1])); st = {}
for l in open(sys.argv[2]):
    z = re.match(r'(\d+) (F|Fb|D1|D1b) lambda.* D1 (\S+) (?:> )?DT (\S+)(?: E F >= (\S+))?', l)
    if z: u = z.groups(); st[int(u[0])] = (u[1], float(u[2]), float(u[3]), float(u[4]) if u[4] else 0)
G = np.abs(rng.normal(size=(1000000, n))); G /= np.linalg.norm(G, axis=1)[:, None]; U = rng.normal(size=(600, n)); U /= np.linalg.norm(U, axis=1)[:, None]; Z = rng.normal(size=(20000, n)); print('# Curated by Paata Ivanisvili')
for cc in (1, 1.5, 2, 2.6, 3.3, 4, 5, 6):
    ro = lambda w: np.minimum(1 / np.abs(w).max(1), cc / np.abs(w).sum(1)); r = ro(G); k = np.mean(r ** 5) ** -.2; hn = np.where(1 / G.max(1) <= cc / G.sum(1), 1., cc / sqrt(n)) * k; r = r * k; E = np.mean; N = E(r ** 6); lam = E(r ** 8) / N; s0, v = N ** (1 / 6), N ** (5 / 6); sec = r / hn
    s = -np.sort(-np.abs(U), axis=1); j = int(cc); hs = k * (s[:, :j].sum(1) + (s[:, j] * (cc - j) if j < n else 0)); a = np.array([np.mean((lambda w: ro(w / np.linalg.norm(w, axis=1)[:, None]) * k)(Z - np.outer(Z @ u, u)) ** 5) for u in U]); x = hs / s0
    i = [i for i, c in enumerate(D) if 'range' not in c and c['cell'][0] <= lam <= c['cell'][1] and c['cell'][2] <= N <= min(c['cell'][3], sqrt(c['cell'][1]))]; assert i, (cc, lam, N); i = i[0]; c = D[i]; assert 'empty' not in c; la, lb, Na, Nb, rr, tf = c['cell']; Nb = min(Nb, sqrt(lb)); d, b, C = c['maj']; M = lambda a: d + b * (a - 1) + C * (a - 1) ** 2; sb = Nb ** (1 / 6)
    ag = np.linspace(YN / (sqrt(lb) / Na), MN * min(1, Nb / sqrt(la)), 6001); Hg = sqrt(la / 8) / sb * chi(ag * max(1, sqrt(la) / Nb)); ga = np.maximum.accumulate([max(0., (M(ag) - Gam(ag, np.maximum(Hg, 1 + .02 * q if q else 0))).min()) for q in range(61)]); xg = np.linspace(sqrt(3 * la / 8) / sb, 1, 801); PP = np.minimum.accumulate([max(0, ((M(ag) - ga[0] - (1 - z ** -6.) / 6) * ag ** -7. - (1 - z))[Hg <= z + 1e-12].min()) for z in xg[1:]])
    gm = lambda z: ga[np.clip(np.floor((z - 1) / .02 + 1e-9), 0, 60).astype(int)] * (z >= 1.02) + ga[0] * (z < 1.02); P = lambda z: np.where(z >= 1, 0, PP[np.clip(np.searchsorted(xg, z, side='left') - 1, 0, 799)]); Psi = E(r ** 5 * (sec - 1) + r ** 5 * sec * P(r / sec / s0)); e = E(M(a) - gm(x)); k_, D1, DT, EF = st[i]
    print('c = %.1f: lambda %.4f, N %.4f, E a = %.4f, entry %d (%s): min (H) %.1e; E Psi = %.4f (without P: %.4f) >= D1 = %.4f; v(1+E M-E gamma)-1 = %.4f <= D_T = %.4f; opposite inequality: %.4f > %.4f' % (cc, lam, N, E(a), i, k_, (M(a) - gm(x) - (1 - x ** -6.) / 6 - a ** 7 * (1 - x + P(x))).min(), Psi, E(r ** 5 * (sec - 1)), D1, v * (1 + e) - 1, DT, log(1 + Psi) - log(v) - log(1 + e), EF), flush=True)
