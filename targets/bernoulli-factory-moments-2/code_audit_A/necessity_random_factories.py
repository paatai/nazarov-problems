"""Curated by Paata Ivanisvili
Audit of N186, Section 4: b_n(f;p) <= C M_n(p), M_n = (rho_n + mu_n)/2, for random exact factories.
A factory decides at the dyadic times n = 1, 2, ..., 2^J, with probabilities d_n(k) and outputs o_n(k) that depend on the number k of heads.
Exact binomial and hypergeometric laws. b_n is replaced by the error of interpolation at Chebyshev nodes (at most 4 times larger, q = 3).
Printed: the largest ratio b_n(f;p)/M_n(p) over all n <= 2^(J-1) and all p in the grid, for each kind of rule, J = 6, 8, 10."""
import numpy as np
from scipy.stats import binom, hypergeom
from scipy.special import expit
rng = np.random.default_rng(186)
q, alpha = 3, 1.0; gamma = 1.6                                             # alpha < gamma < (q+1)/2
P = np.unique(np.concatenate([expit(np.linspace(-9, 9, 73)), [0.0, 1.0]]))
nodes = np.cos((2 * np.arange(q + 1) + 1) * np.pi / (2 * q + 2)); fine = np.linspace(-1, 1, 41)
V = np.vander(nodes, q + 1); F = np.vander(fine, q + 1) @ np.linalg.inv(V)
theta = lambda x: np.arcsin(np.sqrt(x))


def tables(J):
    H = []
    for j in range(J):
        n = 2 ** j; k = np.arange(2 * n + 1); i = np.arange(n + 1); H.append(hypergeom.pmf(i[None, :], 2 * n, k[:, None], n))
    return H


def rule(kind, J, beta):
    d, o = [], []; y0 = rng.choice([rng.uniform(.02, .98), 10 ** rng.uniform(-3, -.3)]); w = rng.uniform(.3, 2.5, J + 1); jump = rng.integers(0, J, 3)
    for j in range(J + 1):
        n = 2 ** j; X = np.arange(n + 1) / n; s = np.sqrt(n) * (theta(X) - theta(y0))
        if kind == 'tube': t = (abs(s) > w[j]).astype(float)
        elif kind == 'one-sided': t = (s > w[j] * rng.choice([.2, 1.5])).astype(float)
        elif kind == 'sudden': t = np.full(n + 1, 1.0 * (j in jump)) * (rng.random(n + 1) < .9)
        elif kind == 'loglog': t = (abs(s) > np.sqrt(np.log(3 + j))).astype(float)
        else: t = rng.random(n + 1) ** 3
        d.append(1 - (1 - t) * 2 ** -beta if j else t * 0)                 # the factor 2^-beta gives P(N > n) <= n^-beta
        o.append(rng.integers(0, 2, n + 1).astype(float) if rng.random() < .5 else (s > 0).astype(float))
    d[-1] = np.ones(2 ** J + 1); return d, o


def run(kind, J, H, beta):
    d, o = rule(kind, J, beta); before = np.ones(2); R, dec = [], []        # conditional probabilities given the number of heads
    for j in range(J + 1):
        dec.append(before * d[j] * o[j]); after = before * (1 - d[j]); R.append(after)
        if j < J: before = H[j] @ after
    def f(x):
        x = np.asarray(x); return sum(binom.pmf(np.arange(2 ** j + 1), 2 ** j, x[..., None]) @ dec[j] for j in range(J + 1))
    Rn = np.array([binom.pmf(np.arange(2 ** j + 1), 2 ** j, P[:, None]) @ R[j] for j in range(J + 1)])
    g = 2.0 ** (-gamma * np.arange(J + 1)); worst = 0; v = P * (1 - P); rho, mu = [], []
    S = np.array([(P ** 2 ** j + (1 - P) ** 2 ** j) * 2.0 ** (-beta * j) for j in range(J + 1)])
    for j in range(J):
        tail = 2 ** (-gamma * (j + 1))
        rho = (1 - 2 ** -gamma) * sum(g[i] * Rn[j - i] for i in range(j + 1)) + tail; mu = (1 - 2 ** -gamma) * sum(g[i] * S[j - i] for i in range(j + 1)) + tail
        n = 2 ** j; D = np.maximum(1 / n, np.sqrt(v / n)); a, b = np.maximum(P - D, 0), np.minimum(P + D, 1)
        xs = ((a + b) / 2)[:, None] + ((b - a) / 2)[:, None] * nodes; xf = ((a + b) / 2)[:, None] + ((b - a) / 2)[:, None] * fine
        err = abs(f(xf) - f(xs) @ F.T).max(1); worst = max(worst, (err / ((rho + mu) / 2)).max())
    return worst


for beta in (0.0, alpha):
    for kind in ('tube', 'one-sided', 'sudden', 'loglog', 'random'):
        out = []
        for J, reps in ((6, 60), (8, 40), (10, 12)):
            H = tables(J); out.append(max(run(kind, J, H, beta) for _ in range(reps)))
        print(f'beta={beta:.0f} {kind:10s} max b_n/M_n for J=6,8,10: ' + '  '.join(f'{x:.3f}' for x in out), flush=True)
