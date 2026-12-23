# Curated by Paata Ivanisvili
"""Independent test of supplement_A.md, S3-S5 (evidence only). nu = positive solution on two arcs of a hyperbola,
nu = image of dt/pi, t in (0,pi), under x(t) = 2cos(arcsin(c sin t)) (branch arcsin(..)+pi for t>pi/2), i.e. nu = (1/2)p^*(arcsine law), p(z)=2+(z^2-4)/c^2.
Cells of equal length on the arcs, segments of half-length (1-2tau)s/2 graded to 0 near the ends of the arcs, tiny segments in the last cells,
masses nu(cell). The elementary solution with these masses is computed by the Gauss-Chebyshev method (q nodes per segment)."""
import numpy as np, sys
c = 1 - .35 * np.exp(1.1j); tau = .04; q = 6
def x(t): return 2 * np.cos(np.arcsin(c * np.sin(t)))                     # right arc: t in (0, pi/2); left arc = -right arc
def run(M, N):
    tt = np.linspace(0, np.pi / 2, 200001); X = x(tt); L = np.concatenate([[0], np.cumsum(np.abs(np.diff(X)))]); s = L[-1] / M
    tb = np.interp(np.arange(M + 1) * s, L, tt); mass = np.diff(tb) / np.pi     # exact masses of the cells
    tm = np.interp((np.arange(M) + .5) * s, L, tt); pm = x(tm); h = 1e-5
    em = x(tm + h) - x(tm - h); em /= np.abs(em)
    idx = np.arange(M); nj = np.minimum(N, np.minimum(idx - 2, M - 3 - idx))     # cells 0,1,2 and the last three are not good
    good = nj >= 1; l = np.where(good, (1 - 2 * tau) * s * np.clip(nj, 0, None) / (2 * N), s * mass / N ** 2)
    p = np.concatenate([pm, -pm]); e = np.concatenate([em, em]); l = np.concatenate([l, l]); m = np.concatenate([mass, mass]); nj = np.concatenate([nj, nj])
    J = len(p); tn = (np.arange(q) + .5) * np.pi / q; tc = np.arange(1, q) * np.pi / q
    Y = (p[:, None] + l[:, None] * e[:, None] * np.cos(tn)).ravel(); Z = (p[:, None] + l[:, None] * e[:, None] * np.cos(tc)).ravel()
    A = np.zeros((J * q, J * q), complex); b = np.zeros(J * q, complex)
    row = (np.arange(J)[:, None] * q + np.arange(q - 1)).ravel(); A[row] = 1 / (Z[:, None] - Y[None, :]) / q
    scale = np.repeat(l, q - 1); A[row] *= scale[:, None]
    for j in range(J): A[j * q + q - 1, j * q:(j + 1) * q] = 1 / q; b[j * q + q - 1] = m[j]
    Q = np.linalg.solve(A, b).reshape(J, q) / m[:, None]
    xl = l[:, None] * np.cos(tn); a = np.pi / s
    Q0 = a * np.cos(a * xl) * np.sqrt((l[:, None] ** 2 - xl ** 2) / (np.sin(a * l[:, None]) ** 2 - np.sin(a * xl) ** 2))
    core = nj == N
    y = np.linspace(-1, 1, 4001)[1:-1]; dist = 0.0                            # L1 distance of the density of nu' from m/s on the core cells
    for j in np.where(core)[0][:: max(1, core.sum() // 40)]:
        f = np.polynomial.chebyshev.chebfit(np.cos(tn), Q[j], q - 1); g = np.polynomial.chebyshev.chebval(y, f) / (np.pi * np.sqrt(1 - y * y)) / l[j]
        dist = max(dist, np.mean(np.abs(g - 1 / s)) * 2 * l[j] + (1 - 2 * l[j] / s))
    I = np.abs(np.cumsum(Q.imag, 1)).max(1) * np.pi / q
    print(f"M={M:4d} N={N:3d} segments={J}: core mass {m[core].sum():.3f}; max|arg Q/m| {np.abs(np.angle(Q)).max():.4f}; min Re Q/m {Q.real.min():.3f};"
          f" max|Q/Q0-1| on the core {np.abs(Q[core]/Q0[core]-1).max():.4f}; max |Im I(t)| {I.max():.5f}; L1-distance of the density from m/s, core, relative: {dist:.3f}")
for M, N in ((40, 8), (80, 12), (160, 20), (240, 26)): run(M, N)
