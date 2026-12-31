"""Curated by Paata Ivanisvili.
Check of 11.1 for one cube R = [0,1]^n and random discrete measures (common point masses allowed):
kappa^2 * int_R int_R (x_1-y_1)^2 dsigma dw <= 2*C_R^2, kappa = n^(-N/2), N = n+1,
C_R = best constant in ||1_R T(1_R q)||_{L^2(w)} <= C ||1_R q||_{L^2(sigma)}, q in span{1,y_1} (truncation a -> 0)."""
import numpy as np
rng = np.random.default_rng(1)
worst = {}
for n in (1, 2, 3):
    N = n + 1; kap = n ** (-N / 2.0); w_ = 0.0
    for trial in range(4000):
        m = rng.integers(2, 7)
        P = rng.random((m, n))
        if trial % 3 == 0: P[:, 0] = 0.5 + 10.0 ** rng.uniform(-6, 0) * (P[:, 0] - 0.5)
        s = 10.0 ** rng.uniform(-5, 5, m); w = 10.0 ** rng.uniform(-5, 5, m)
        if trial % 2: w[rng.integers(0, m)] = 0.0
        b = np.stack([np.ones(m), P[:, 0]], 1)
        d = np.linalg.norm(P[:, None] - P[None], axis=2); K = np.where(d > 0, np.where(d > 0, d, 1) ** (-float(N)), 0)
        B = b * np.sqrt(s)[:, None]                      # Sigma = B^T B
        U, S, Vt = np.linalg.svd(B, full_matrices=False) # orthonormal basis of span{1,y_1} in L^2(sigma)
        keep = S > 1e-13 * S[0]; U = U[:, keep]
        k = (P[:, None, 0] - P[None, :, 0]) * K
        A = np.sqrt(w)[:, None] * k * np.sqrt(s)[None]
        CR2 = np.linalg.norm(A @ U, 2) ** 2
        I = np.einsum('i,j,ij->', w, s, (P[:, None, 0] - P[None, :, 0]) ** 2)
        if CR2 > 0: w_ = max(w_, kap ** 2 * I / (2 * CR2))
    worst[n] = w_
print("largest value of kappa^2 I/(2 C_R^2) (must be <= 1):", {k: round(float(v), 4) for k, v in worst.items()})
