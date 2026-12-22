# Curated by Paata Ivanisvili
# Check of Lemma 2: polynomials of degree <= t in each variable, norm L^2 of the Chebyshev measure; N_X(t,eta) = number of singular values >= eta
# of p -> (p(x))_{x in X}.  Claim: N_X(3t/2, 2^{2m+1} t^{5m/2} eta^2) <= 2^{m+2} (3+2 log t)^m N_X(t,eta).   Also the inequality |p| <= sqrt2 t |sin p(cos)|.
import numpy as np
rng = np.random.default_rng(3)
def V(X, L):
    th = np.arccos(X); M = np.ones((len(X), 1))
    for a in range(X.shape[1]):
        c = np.cos(np.outer(th[:, a], np.arange(L + 1))) * np.sqrt(2); c[:, 0] = 1
        M = (M[:, :, None] * c[:, None, :]).reshape(len(X), -1)
    return np.linalg.svd(M, compute_uv=False)
worst = 0
for m, k in ((1, 12), (2, 36), (3, 64)):
    s = np.linspace(-.45, .45, k)
    sets = {'random': rng.uniform(-.5, .5, (k, m)), 'near a curve': np.stack([s**(i + 1) + 1e-5 * rng.normal(size=k) for i in range(m)], 1),
            'clusters': rng.uniform(-.4, .4, (4, m))[rng.integers(0, 4, k)] + 1e-3 * rng.normal(size=(k, m))}
    for name, X in sets.items():
        for t in (2, 4, 6) if m < 3 else (2, 4):
            a, b = V(X, t), V(X, 3 * t // 2)
            for e in 10.0**np.arange(1, -8, -.2):
                N, N2 = (a >= e).sum(), (b >= 2**(2 * m + 1) * t**(2.5 * m) * e * e).sum()
                assert N2 <= 2**(m + 2) * (3 + 2 * np.log(t))**m * N
                N3 = (b >= e * e).sum()
                if N: worst = max(worst, N3 / N)
print('Lemma 2 holds in all cases; largest ratio N(3t/2, eta^2)/N(t, eta) without the polynomial factor:', round(worst, 2))
for t in (3, 10, 40):
    B = np.array([[np.sqrt(2) if (b - 1 - j) % 2 == 0 and j <= b - 1 else 0 for b in range(1, t + 1)] for j in range(t)]); B[0] /= np.sqrt(2)
    B2 = B * np.sqrt(2)                     # sin b.theta (norm 1/sqrt2) -> U_{b-1} in the basis 1, sqrt2 cos j.theta
    print('t =', t, ' norm of f -> f/sin :', round(np.linalg.norm(B2, 2), 3), ' bound sqrt2 t =', round(np.sqrt(2) * t, 3))
