# Curated by Paata Ivanisvili
"""Adversarial minimisation of the Lemma 4 ratio, and of its half-plane limit
 sup (1+Re s)^{2q-al} |int_0^inf F(s+v)^2 v^{al-1} dv| / sup((1+Re s)^q |F|)^2 , F = sum c_j exp(-l_j (s+1))."""
import numpy as np
from scipy.optimize import minimize
from scipy.special import gamma, gammaln
rng = np.random.default_rng(5)

def mu(k, al):
    k = np.asarray(k, float)
    return np.exp(gammaln((k + 1) / 2) + gammaln(al + .5) - gammaln(.5) - gammaln((k + 1) / 2 + al))

def make(d, K, P):
    al = (d - 2) / 2; q = d + 1
    ks = np.arange(2, K + 1, 2); n = len(ks)
    r = np.concatenate([np.linspace(.05, .9, 25), 1 - np.geomspace(.1, .3 / K, 30)])
    nth = 6 * K; th = np.linspace(0, np.pi, nth, endpoint=False)
    w = (r[:, None] * np.exp(1j * th)[None, :]).ravel(); ra = np.abs(w)
    V = w[:, None] ** ks[None, :]                      # f = V c
    W1 = (1 - ra) ** q; W2 = (1 - ra) ** (2 * q - al)
    scale = np.array([1 / (W1 * ra ** k).max() for k in ks])
    V = V * scale
    m1 = mu(ks, al)
    M2 = mu(ks[:, None] + ks[None, :], al) - m1[:, None] * m1[None, :]
    def fg(x):
        c = x[:n] + 1j * x[n:]
        f = V @ c
        a1 = W1 * np.abs(f)
        N1 = (np.mean(a1 ** P)) ** (1 / P)
        Vc = V * c
        VM = Vc @ M2                                    # sum_j c_j w^kj M2[j,k]
        Q = np.sum(VM * Vc, 1)
        a2 = W2 * np.abs(Q)
        N2 = (np.mean(a2 ** P)) ** (1 / P)
        val = np.log(N2) - 2 * np.log(N1)
        # gradient: d|z| = Re(conj z dz)/|z|
        g1 = a1 ** (P - 2) * W1 ** 2 * np.conj(f) / (np.sum(a1 ** P))
        g2 = a2 ** (P - 2) * W2 ** 2 * np.conj(Q) / (np.sum(a2 ** P))
        dc1 = g1 @ V
        dQ = 2 * VM * V
        dc2 = g2 @ dQ
        dc = dc2 - 2 * dc1
        return val, np.concatenate([dc.real, -dc.imag])
    def true(x):
        c = x[:n] + 1j * x[n:]
        f = V @ c; Vc = V * c; Q = np.sum((Vc @ M2) * Vc, 1)
        return (W2 * np.abs(Q)).max() / (W1 * np.abs(f)).max() ** 2
    return n, fg, true

for d in (3, 4, 5):
    for K in (8, 16, 40):
        n, fg, true = make(d, K, 24)
        best = 1e9
        for tr in range(14):
            x0 = rng.normal(size=2 * n) * np.concatenate([rng.random(n) < .7] * 2)
            res = minimize(fg, x0, jac=True, method='L-BFGS-B', options=dict(maxiter=1500))
            best = min(best, true(res.x))
        print('d=%d degree<=%d: smallest ratio after optimisation %.4g' % (d, K, best), flush=True)
