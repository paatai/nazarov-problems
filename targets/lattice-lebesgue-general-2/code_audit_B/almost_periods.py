"""Curated by Paata Ivanisvili
Audit of N223, part 3, Theorem B5, Steps 1, 2, 4 (n = d = 2): a lattice of almost periods, and the comparison of the coset with one slice of the window.
theta_1, theta_2: independent quadratic/cubic irrationals.  For given N and lam the vectors w_i are searched in (N/lam) e_i + [0,K)^2, K = N^(1/2), with the smallest
|Theta w_i|_T; a in floor(b)+[0,K)^2 with Theta a + s0 closest to s_*.  Window U = {(x,s): |x| < r(x/|x|,s)}  minus / plus a strip whose position depends on s:
a set whose slices are different star-like sets with corners and thin parts.  S = {m : a + A m in R(N,b,s0)}, S_* = Z^2 cap lam U^{s_*}.
Printed: rho_w = max |Theta w_i|, rho_a, the size of E, #(S sym.diff. S_*), #S_*, and the number of m with (m/lam, s_*) within the distance
d = 2(|a-b|/N + |E| + rho_a + 2 lam rho_w) of the boundary of U (computed by sampling the window), which must bound the difference."""
import numpy as np
rng = np.random.default_rng(7); r2, r3, r5, c2 = 2 ** .5, 3 ** .5, 5 ** .5, 2 ** (1 / 3)
TH = np.array([[r2, r3], [r5, c2 * r2]])                                   # rows theta_1, theta_2
tor = lambda y: np.abs(y - np.round(y))


def U(x, s):                                                              # x (...,2), s (...,2) mod 1
    s = s - np.floor(s); ph = np.arctan2(x[..., 1], x[..., 0]); rad = np.hypot(x[..., 0], x[..., 1])
    star = rad < .55 + .25 * np.abs(((3 * ph / (2 * np.pi) + s[..., 0]) % 1) - .5) + .1 * (s[..., 1] > .4)
    strip = (np.abs(x[..., 0] * np.cos(2 * np.pi * s[..., 1]) + x[..., 1] * np.sin(2 * np.pi * s[..., 1])) < .04) & (rad < 1)
    return star ^ (strip & (s[..., 0] < .7))


for N, lam in ((10 ** 5, 8), (10 ** 6, 12), (10 ** 7, 18), (10 ** 8, 26)):
    K = int(min(N ** .5, 4000)); g = np.stack(np.meshgrid(np.arange(K), np.arange(K), indexing='ij'), -1).reshape(-1, 2)
    base = np.round(N / lam * np.eye(2)).astype(np.int64); w = []
    for i in range(2):
        c = base[i] + g; t = tor(c @ TH.T).max(1); j = t.argmin(); w.append(c[j]); w_err = t[j] if i == 0 else max(w_err, t[j])
    A = np.array(w).T; E = np.linalg.norm(A * lam / N - np.eye(2), 2); out = []
    for _ in range(6):
        b = rng.uniform(0, 1e3, 2); s0 = rng.random(2); ss = np.array([.23, .81])
        c = np.floor(b).astype(np.int64) + g; t = tor(c @ TH.T + s0 - ss).max(1); j = t.argmin(); a = c[j]; ra = t[j]
        r = int(1.6 * lam); M = np.stack(np.meshgrid(np.arange(-r, r + 1), np.arange(-r, r + 1), indexing='ij'), -1).reshape(-1, 2); k = a + M @ A.T
        S = U((k - b) / N, k @ TH.T + s0); S0 = U(M / lam, np.broadcast_to(ss, M.shape)); d = 2 * (np.linalg.norm(a - b) / N + E + ra + 2 * lam * w_err); near = np.zeros(len(M), bool)
        for _ in range(400):
            near |= U(M / lam + rng.uniform(-d, d, M.shape), ss + rng.uniform(-d, d, M.shape)) != S0
        out.append((int((S ^ S0).sum()), int(S0.sum()), int(near.sum()), ra, d))
    print(f'N = {N:.0e}, lam = {lam}, K = {K}: rho_w = {w_err:.1e}, |E| = {E:.1e}, d = {out[0][4]:.3f}; (difference, #S_*, near boundary): {[o[:3] for o in out]}', flush=True)
