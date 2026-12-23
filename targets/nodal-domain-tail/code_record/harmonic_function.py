# Curated by Paata Ivanisvili
"""Third reading of nodal-domain-tail: the two forms of the harmonic function (evidence only).
U : the finite sum of Lemma 2.1 of blind_reconstruction_A.md.
H : the double integral of constructor_A.md, over p > P, q > Q, of [(Q+p)^2 (P+q)^2 - (z+p)^2 (x+q)^2] (p+q)^(-w-3), w = 3 - eta.
State: levels P, Q; levels x <= P, z <= Q at which the two directions were explored last.
Test 0: H = U / Gamma(6-eta), by quadrature.
Test 1: E U(after one phase) = U(before), by quadrature with the law P(R <= q) = ((q+x)/(q+P))^2.
Test 2: U vanishes at dead states, is positive elsewhere, homogeneous of degree eta.
Test 3: simulation of the chain: P(P+Q reaches T) * T^eta is constant.
"""
import numpy as np
from mpmath import mp, mpf, gamma, sqrt, quad, inf
mp.dps = 30
eta = (5 - sqrt(13 + 4 * sqrt(5))) / 2; a = [1, 2, 2]


def U(x, z, P, Q):
    A, B, s = P + z, Q + x, P + Q
    return -sum(a[i] * a[j] * gamma(4 - eta - i - j) * A**(2 - i) * B**(2 - j) * s**(eta - 4 + i + j) for i in range(3) for j in range(3))


def H(x, z, P, Q):
    # p = P + r (1-v), q = Q + r v; the numerator is a polynomial of degree 3 in r
    f = lambda r, v: r * ((Q + P + r * (1 - v))**2 * (P + Q + r * v)**2 - (z + P + r * (1 - v))**2 * (x + Q + r * v)**2) * (P + Q + r)**(eta - 6)
    g = lambda t: quad(lambda v: f(t / (1 - t), v), [0, 1]) / (1 - t)**2
    return quad(g, [0, mpf(1) / 2, mpf(9) / 10, 1])


mp.dps = 15
e0 = max(abs(H(*st) * gamma(6 - eta) / U(*st) - 1) for st in [(mpf(0), mpf(0), mpf(1), mpf(1)), (mpf(1) / 2, mpf(1), mpf(2), mpf(3)), (mpf(2), mpf(1), mpf(2), mpf(5))])
print('test 0: H Gamma(6-eta)/U = 1, largest error: %.1e' % e0)
mp.dps = 30
rng = np.random.default_rng(93); worst = 0; pos = True
for _ in range(12):
    P, Q = [mpf(float(v)) for v in 10 ** rng.uniform(-1, 1, 2)]; x, z = P * mpf(float(rng.random())), Q * mpf(float(rng.random()))
    F = lambda q: ((q + x) / (q + P))**2; dF = lambda q: 2 * (q + x) * (P - x) / (q + P)**3
    lhs = F(Q) * U(P, z, P, Q) + quad(lambda q: U(P, z, P, q) * dF(q), [Q, 2 * Q + P, 10 * (P + Q), 1000 * (P + Q), 10**6 * (P + Q), inf])
    worst = max(worst, abs(lhs / U(x, z, P, Q) - 1)); pos &= U(x, z, P, Q) > 0
print('eta = %.12f, eta/(2-eta) = %.12f' % (eta, eta / (2 - eta)))
print('test 1: largest relative error of the martingale identity: %.1e' % worst)
print('test 2: positive at random states: %s; at a dead state: %.1e; homogeneous: %.1e' % (pos, U(2, 3, 2, 3), U(1, 2, 4, 3) * 5**eta / U(5, 10, 20, 15) - 1))

N = 1500000; g = np.random.default_rng(94); x = np.zeros(N); z = np.zeros(N); P = np.ones(N); Q = np.ones(N); reach = np.full(N, 2.)
alive = np.arange(N); col = True
while len(alive):
    u = np.sqrt(g.random(len(alive)))                        # solve ((q+x)/(q+P))^2 = u^2
    if col:
        q = (u * P[alive] - x[alive]) / (1 - u); new = np.maximum(Q[alive], q); x[alive] = P[alive]; Q[alive] = new
    else:
        q = (u * Q[alive] - z[alive]) / (1 - u); new = np.maximum(P[alive], q); z[alive] = Q[alive]; P[alive] = new
    s = P[alive] + Q[alive]; reach[alive] = np.maximum(reach[alive], s); col = not col
    alive = alive[(s < 1e9) & ~((x[alive] == P[alive]) & (z[alive] == Q[alive]))]
print('test 3: P(sigma reaches T) T^eta for T = 10^2..10^8:', ' '.join('%.3f' % ((reach >= 10.**k).mean() * 10**(k * float(eta))) for k in range(2, 9)))
