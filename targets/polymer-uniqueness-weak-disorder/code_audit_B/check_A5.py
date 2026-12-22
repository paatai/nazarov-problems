"""Audit B: Lemma P1 of constructor_A5.md on finite models.  E = {1..N} with intensities rho_i, 'paths' = subsets V_k of E with weights m_k."""
import numpy as np
rng = np.random.default_rng(7)
beta = 0.6; lam = np.exp(beta) - 1
w = dict(second=0., overlap=0., jensen=1e9, norm=0., mono=1e9)
for rep in range(60):
    N, K = 14, 9
    rho = rng.uniform(.05, .5, N); V = rng.random((K, N)) < .45; m = rng.dirichlet(np.ones(K))
    vol = V @ rho
    # exact expectations by independence of the coordinates (Poisson(rho_i))
    k = np.arange(0, 60); from math import lgamma
    pm = np.array([np.exp(-r + k * np.log(r) - np.array([lgamma(a + 1) for a in k])) for r in rho])
    for a in range(3):
        i, j = rng.integers(0, K, 2); D = V[i] & V[j]; dD = rho[D].sum()
        e = np.prod([(pm[s] * np.exp(beta * k * (int(V[i, s]) + int(V[j, s])))).sum() for s in range(N)]) * np.exp(-lam * (vol[i] + vol[j]))
        w['second'] = max(w['second'], abs(e / np.exp(lam**2 * dD) - 1))
        f = sum((pm[s] * k * np.exp(2 * beta * k)).sum() / (pm[s] * np.exp(2 * beta * k)).sum() for s in range(N) if D[s])
        w['overlap'] = max(w['overlap'], abs(e * f - np.exp(2 * beta) * dD * np.exp(lam**2 * dD)))
    Z = lambda xi: (m * np.exp(beta * (V @ xi) - lam * vol)).sum()
    for _ in range(300):
        eta, xi = rng.poisson(3 * rho), rng.poisson(3 * rho)
        mu = m * np.exp(beta * (V @ eta) - lam * vol); mu /= mu.sum()
        h = mu @ V                                             # h_eta(p) = mu_eta(p in V)
        diff = np.maximum(eta - xi, 0)
        w['jensen'] = min(w['jensen'], np.log(Z(xi)) - np.log(Z(eta)) + beta * (h @ diff))   # must be >= 0
        w['mono'] = min(w['mono'], Z(xi) - Z(np.minimum(eta, xi)))                             # must be >= 0
        # Z(eta)^2 int h^2 d eta = E x E [e e~ eta(V cap V~)] with equality for the sum over pairs
        lhs = Z(eta)**2 * (eta * h**2).sum()
        ek = m * np.exp(beta * (V @ eta) - lam * vol); O = (V * eta) @ V.T
        w['norm'] = max(w['norm'], abs(lhs - ek @ O @ ek) / max(1e-12, lhs))
print('E e(V)e(V~) = exp(lam^2|D|): max rel. error %.1e; E[e e~ eta(D)] = e^{2b}|D|exp(lam^2|D|): max error %.1e' % (w['second'], w['overlap']))
print('min of ln Z(xi) - ln Z(eta) + b int h_eta d(eta\\xi) over 18000 pairs: %.4f (must be >= 0); min Z(xi)-Z(eta ^ xi): %.1e (>= 0)' % (w['jensen'], w['mono']))
print('identity Z^2 int h^2 d eta = sum over pairs: max rel. error %.1e' % w['norm'])

# Reitzner's inequality P(B) P(d(eta,B) >= s) <= exp(-s^2/4) for B = {Z <= eps} in a small model; d is computed as the distance of 0 from the
# convex hull of the vectors (eta\xi)_i / sqrt(eta_i) (dual form), by Frank-Wolfe, so the printed value is an upper bound for d.
N, K = 6, 5
rho = np.full(N, .8); V = rng.random((K, N)) < .5; m = rng.dirichlet(np.ones(K)); vol = V @ rho
import itertools
grid = np.array(list(itertools.product(range(4), repeat=N)))
from math import factorial
pr = np.prod([np.exp(-rho[i]) * rho[i]**grid[:, i] / np.array([factorial(a) for a in grid[:, i]]) for i in range(N)], axis=0)
Zg = (m[None] * np.exp(beta * (grid @ V.T) - lam * vol)).sum(1)
order = np.argsort(Zg); c = np.cumsum(pr[order]); B = order[:np.searchsorted(c, .08) + 1]
PB = pr[B].sum(); xi = grid[B]
res = []
for idx in rng.choice(len(grid), 400, p=pr / pr.sum()):
    e = grid[idx]; s = np.sqrt(np.maximum(e, 1)); U = np.maximum(e[None] - xi, 0) / s
    x = U[0].astype(float)
    for it in range(1500):
        g = U @ x; a = g.argmin(); q = U[a] - x; den = q @ q
        if x @ x - g[a] < 1e-10 or den == 0: break
        x = x + min(1, max(0, -(x @ q) / den)) * q
    res.append(np.sqrt(x @ x))
res = np.array(res)
print('Reitzner, small model: P(B)=%.3f; max over s of P(B)P(d>=s)exp(s^2/4) = %.3f (<= 1)' % (PB, max(PB * (res >= s - 1e-6).mean() * np.exp(s * s / 4) for s in np.unique(res))))
