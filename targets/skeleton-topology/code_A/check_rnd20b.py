import numpy as np
from neumann_bie import fourier_curve, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at
import check_rnd20  # recomputes the exact coefficients of rnd20
c = check_rnd20.target
N = 2048
z0, dz0, d2z0 = fourier_curve(c, N)
z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
S = solve_sinks(z, dz, d2z, 0, [])
n = S['n']
b1 = U_at(S, z - 0.02 * n); b2 = U_at(S, z - 0.04 * n)
b0 = 2 * b1 - b2                      # linear extrapolation to the boundary (U_n = 0 there, so b0 ~ b1 - small)
jm = int(np.argmax(b0))
# unimodality of boundary values (count local maxima of b0 along the closed curve)
locmax = [j for j in range(N) if b0[j] > b0[j - 1] and b0[j] >= b0[(j + 1) % N]]
print("boundary maxima (index, value):", [(j, round(float(b0[j]), 4)) for j in locmax])
print("outlet index 0; global boundary max at", jm, "U=%.5f" % b0[jm])
prof = U_at(S, z[jm] - np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.4]) * n[jm])
print("inward profile at boundary max:", np.round(prof - b0[jm], 5))
# fine grid search for the global max of U over the domain
xs = np.linspace(z.real.min(), z.real.max(), 260); ys = np.linspace(z.imag.min(), z.imag.max(), 260)
X = xs[None, :] + 1j * ys[:, None]
ins = inside(z[::2], X)
dist = np.min(np.abs(X[..., None] - z[::8]), axis=-1)
ok = ins & (dist > 0.03)
Ug = np.full(X.shape, -np.inf); Ug[ok] = U_at(S, X[ok])
i, j = np.unravel_index(np.argmax(Ug), Ug.shape)
print("grid max U=%.5f at %s, distance to boundary %.3f; boundary max U=%.5f" % (Ug[i, j], np.round(X[i, j], 3), dist[i, j], b0[jm]))
