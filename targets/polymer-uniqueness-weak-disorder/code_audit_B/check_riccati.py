"""Audit B: the differential inequality of constructor_A3.md, Section 4.6, on a small Gaussian polymer (exact transfer matrices, Monte Carlo over the noise).
Model: walk on the cycle Z_m, n steps, i.i.d. Gaussian weights; Z(g) = E exp(g sum w - g^2 n/2), O(g) = replica overlap, G(g) = -E ln Z(g).
Checks: G' = g E O;  Var ln Z <= g^2 E O;  c1 <= 4 g G'/G^2 when G >= 2 ln 2, c1 = P(Z >= 1/2);  E Z^{-q} nondecreasing in g (convex order)."""
import numpy as np
rng = np.random.default_rng(3)
m, n, S = 9, 40, 6000
P = np.zeros((m, m))
for i in range(m): P[i, (i + 1) % m] = P[i, (i - 1) % m] = .5
w = rng.standard_normal((S, n, m))


def run(g):
    a = np.zeros((S, m)); a[:, 0] = 1; F = []                       # forward
    for k in range(n):
        a = (a @ P) * np.exp(g * w[:, k] - g * g / 2); F.append(a.copy())
    Z = a.sum(1); b = np.ones((S, m)); O = np.zeros(S)
    for k in range(n - 1, -1, -1):
        O += ((F[k] * b)**2).sum(1) / Z**2                          # mu(X_k=x)^2
        b = (b * np.exp(g * w[:, k] - g * g / 2)) @ P.T
    return np.log(Z), O


print('  g      G      G\'(num)  g E O    Var lnZ  g^2 E O   c1=P(Z>=1/2)  4 g G\'/G^2   E Z^-1    E Z^-2')
prev = None
for g in (.2, .4, .6, .8, 1.0, 1.2):
    L, O = run(g); e = 1e-3; dG = -(run(g + e)[0] - run(g - e)[0]).mean() / (2 * e); G = -L.mean()
    print(f'{g:4.1f} {G:7.3f} {dG:9.3f} {g*O.mean():8.3f} {L.var():8.3f} {g*g*O.mean():8.3f} {(L>=np.log(.5)).mean():10.3f} {4*g*dG/G**2:12.3f} {np.exp(-L).mean():10.3f} {np.exp(-2*L).mean():11.3f}')
