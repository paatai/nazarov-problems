# Curated by Paata Ivanisvili
"""Sanity check of the monotone step for two-sided configurations (no proof uses it).
Start: a finite configuration in a weak harmonic confinement; block of particles a..N, particle N
pinned, right exterior frozen, gaps of the left exterior multiplied by S (left exterior attached to
the block).  The block is kept with the force differences it had at S = 1 replaced by 0-equilibrium
differences after absorbing the confinement into the frozen right exterior is NOT possible exactly,
so we first re-solve the block for S = 1 (force differences 0) and then compare S > 1 with S = 1."""
import numpy as np
rng = np.random.default_rng(3)

def F(z, w, beta):
    d = z[:, None] - z[None, :]
    ad = np.abs(d) + np.eye(len(z))
    return (np.sign(d) * ad ** (-beta)) @ w

def positions(g, S, a, N, gl, right):
    zb = np.r_[-np.cumsum(g[::-1])[::-1], 0.0]              # block a..N, z_N = 0
    left = zb[0] - np.cumsum((S * gl)[::-1])[::-1]
    return np.r_[left, zb, right]

def solve(g, S, a, N, gl, right, w, beta):
    n = len(g)
    for it in range(200):
        z = positions(g, S, a, N, gl, right)
        r = np.diff(F(z, w, beta))[a:N]
        if np.max(np.abs(r)) < 1e-11: return g, np.max(np.abs(r))
        J = np.zeros((n, n))
        for m in range(n):
            h = 1e-6 * g[m]; gp = g.copy(); gp[m] += h; gm = g.copy(); gm[m] -= h
            J[:, m] = (np.diff(F(positions(gp, S, a, N, gl, right), w, beta))[a:N]
                       - np.diff(F(positions(gm, S, a, N, gl, right), w, beta))[a:N]) / (2 * h)
        step = np.linalg.solve(J, -r)
        t = 1.0
        while np.any(g + t * step <= 0.2 * g): t *= 0.5
        g = g + t * step
    return g, np.max(np.abs(r))

worst = -1.0; res = 0.0
for beta in (0.2, 0.5, 0.8):
    for trial in range(25):
        a, n, b = 6, int(rng.integers(3, 9)), 6
        tot = a + n + 1 + b
        w = np.exp(rng.uniform(-1.5, 1.5, tot)); N = a + n
        gl = np.exp(rng.uniform(-0.5, 0.5, a)); right = np.cumsum(np.exp(rng.uniform(-0.5, 0.5, b)))
        g1, r1 = solve(np.ones(n), 1.0, a, N, gl, right, w, beta)
        g = g1
        for S in (1.3, 1.8, 3.0, 6.0):
            g, r2 = solve(g, S, a, N, gl, right, w, beta)
            q = g / g1
            worst = max(worst, np.max(np.diff(q)) / q.max()); res = max(res, r1, r2)
print("largest increase along the block of g_i(S)/g_i(1):", worst, " (negative: strictly decreasing);  residual:", res)
