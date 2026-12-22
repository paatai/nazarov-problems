"""Curated by Paata Ivanisvili
Audit of N186, Lemma 5.1(b): the sum S = sum_{k<=m} exp(-lambda s_k^2) must stay bounded when the number of dyadic scales grows.
Self-similar Gaussian limit in the interior: X_k ~ N(sigma, 1/k), k = 2^j, entropy k(sigma-tau)^2/2.  Rule: T > 2^j iff -l_i <= sqrt(2^i) X <= r_i for
all i <= j; M_j = P(G_gamma T > 2^j) from (2.4).  P_k(u) = {sigma : c M_k(sigma) < u}, u = M_m(tau), s_k^2 = 2^k dist(tau, P_k(u))^2 / 2.
The theorem has c = C_2^4 (then s_k >= 3 and S is tiny); here c = 2, which is harder.  Control: a family that is not a survival function."""
import numpy as np
rng = np.random.default_rng(5); gamma = 0.7; h = 0.05; z = np.arange(-7, 7 + h / 2, h)


def survival(l, r, sig):
    J = len(l); R = np.empty((J, len(sig)))
    f = np.exp(-.5 * (z[:, None] - sig) ** 2) / np.sqrt(2 * np.pi) * h
    for j in range(J):
        if j:
            mu = sig * 2 ** ((j - 1) / 2); g = np.empty_like(f)
            for a in range(len(sig)):
                if f[:, a].sum() < 1e-250: g[:, a] = 0; continue
                w = z * np.sqrt(2) - mu[a]; g[:, a] = np.exp(-.5 * (w[:, None] - z[None, :]) ** 2) @ f[:, a] * np.sqrt(2) / np.sqrt(2 * np.pi) * h
            f = g
        f = np.where((z >= -l[j]) & (z <= r[j]), 1, 0)[:, None] * f; R[j] = f.sum(0)
    return R


def regular(R):
    J = len(R); g = 2.0 ** (-gamma * np.arange(J)); return np.array([(1 - 2 ** -gamma) * sum(g[i] * R[j - i] for i in range(j + 1)) + 2 ** (-gamma * (j + 1)) for j in range(J)])


def worst(M, sig, c, lams):
    J = len(M); best = np.zeros(len(lams)); d2 = (sig[:, None] - sig[None, :]) ** 2 / 2
    for m in range(J):
        for a in range(len(sig)):
            u = M[m, a]; s2 = np.array([2.0 ** k * d2[a][c * M[k] < u].min() if (c * M[k] < u).any() else np.inf for k in range(m + 1)])
            best = np.maximum(best, [np.exp(-lam * s2).sum() for lam in lams])
    return best


lams = (1, 2, 4, 8)
kinds = {'constant tube 1.0': lambda J: (np.full(J, 1.0),) * 2, 'constant tube 2.0': lambda J: (np.full(J, 2.0),) * 2,
         'tube sqrt(2 loglog)': lambda J: (np.sqrt(2 * np.log(np.arange(J) + 3)),) * 2, 'tube sqrt(loglog)': lambda J: (np.sqrt(np.log(np.arange(J) + 3)),) * 2,
         'one-sided 0.5 / 3': lambda J: (np.full(J, .5), np.full(J, 3.0)), 'random widths': lambda J: (rng.uniform(.2, 3.5, J), rng.uniform(.2, 3.5, J)),
         'long tubes, sudden cuts': lambda J: (np.where(np.arange(J) % 7 == 6, .3, 3.2),) * 2}
for name, w in list(kinds.items()) + [('CONTROL (no rule)', None)]:
    for J in (10, 20, 30):
        t = 2.0 ** (-np.arange(-4, J + 5, .34) / 2); sig = np.sort(np.concatenate([-t, [0], t]))
        if w is None: M = np.where(np.sqrt(2.0 ** np.arange(J))[:, None] * abs(sig) <= 1, 1.0, .02)
        else: l, r = w(J); M = regular(survival(l, r, sig))
        print(f'{name:24s} J={J:2d}  sup S for lambda = 1, 2, 4, 8: ' + '  '.join(f'{x:8.2e}' for x in worst(M, sig, 2.0, lams)), flush=True)
