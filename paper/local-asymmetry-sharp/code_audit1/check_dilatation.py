# Curated by Paata Ivanisvili
# Audit 1: Theorem E(ii), pointwise.  For random (not necessarily symmetric) matrices A with
# <A xi,xi> >= |xi|^2/L and |A xi| <= L|xi|, the map with gradient rows (xi, (-(A xi)_2,(A xi)_1)) has
# |dbar Psi|/|d Psi| <= (K-1)/(K+1), K+1/K = L+L^3.  Also T_A 1 for radial scalar A (exact) against L/2.
import numpy as np

rng = np.random.default_rng(3)
bad = 0
for L in (1.0, 1.2, 2.0, 5.0):
    T = L + L ** 3
    K = (T + np.sqrt(max(T * T - 4, 0))) / 2
    k = (K - 1) / (K + 1)
    worst, cnt = 0.0, 0
    N = 400000
    # A = symmetric part with eigenvalues in [1/L, L] plus an antisymmetric part, rejected if |A| > L
    e = np.exp(rng.uniform(-np.log(L), np.log(L), (N, 2))) if L > 1 else np.ones((N, 2))
    t = rng.uniform(0, np.pi, N)
    b = rng.uniform(-L, L, N) * (L > 1)
    c, s = np.cos(t), np.sin(t)
    a11 = e[:, 0] * c * c + e[:, 1] * s * s
    a22 = e[:, 0] * s * s + e[:, 1] * c * c
    a12 = (e[:, 0] - e[:, 1]) * c * s
    A = np.stack([np.stack([a11, a12 - b], -1), np.stack([a12 + b, a22], -1)], -2)
    nrm = np.linalg.svd(A, compute_uv=False)[:, 0]
    A = A[nrm <= L * (1 + 1e-12)]
    ph = rng.uniform(0, 2 * np.pi, len(A))
    xi = np.stack([np.cos(ph), np.sin(ph)], -1)
    P = np.einsum('nij,nj->ni', A, xi)
    ux, uy, vx, vy = xi[:, 0], xi[:, 1], -P[:, 1], P[:, 0]
    db = 0.5 * np.abs((ux - vy) + 1j * (vx + uy))
    d = 0.5 * np.abs((ux + vy) + 1j * (vx - uy))
    r = (db / d).max()
    ok = r <= k + 1e-9
    bad += not ok
    print('L=%.1f  matrices %d  max |dbar|/|d| = %.4f  bound %.4f  %s' % (L, len(A), r, k, 'ok' if ok else 'FAIL'))
print('radial scalar A >= 1/L: sup T_A 1 = int_0^1 s/(2a) ds <= L/4 <= L/2')
print('FAILURES:', bad)
