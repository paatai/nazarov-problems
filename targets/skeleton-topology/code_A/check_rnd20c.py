import numpy as np, sys, io, contextlib
from neumann_bie import fourier_curve, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at
with contextlib.redirect_stdout(io.StringIO()):
    import check_rnd20
c = check_rnd20.target
N = 4096
z0, dz0, d2z0 = fourier_curve(c, N)
z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
S = solve_sinks(z, dz, d2z, 0, [])
n = S['n']; sp = np.abs(dz); kap = (dz.conjugate() * d2z).imag / sp ** 3
b1 = U_at(S, z - 0.012 * n); b2 = U_at(S, z - 0.024 * n); b0 = 2 * b1 - b2
loc = [j for j in range(N) if b0[j] > b0[j - 1] and b0[j] >= b0[(j + 1) % N]]
print("b maxima:", [(j, round(float(b0[j]), 5), round(float(kap[j]), 2)) for j in loc])
for j in loc:
    d = np.array([0.012, 0.03, 0.06, 0.1, 0.15, 0.2, 0.3])
    pr = U_at(S, z[j] - d * n[j])
    print(" inward profile at", j, np.round(pr - b0[j], 5))
# local search for interior local maxima near the first b-maximum
j = loc[0]
T = z[j]; nn = n[j]; tt = 1j * nn
best = None
G = []
for a in np.linspace(-0.4, 0.4, 81):
    row = []
    for dd in np.linspace(0.012, 0.6, 99):
        row.append(T - dd * nn + a * tt)
    G.append(row)
G = np.array(G)
ins = inside(z[::2], G)
dist = np.min(np.abs(G[..., None] - z[::4]), axis=-1)
ok = ins & (dist > 0.01)
Ug = np.full(G.shape, -np.inf); Ug[ok] = U_at(S, G[ok])
lm = []
for p in range(1, G.shape[0] - 1):
    for q in range(1, G.shape[1] - 1):
        nb = Ug[p - 1:p + 2, q - 1:q + 2]
        if ok[p, q] and np.all(np.isfinite(nb)) and Ug[p, q] >= nb.max():
            lm.append((np.round(G[p, q], 4), round(float(Ug[p, q]), 6), round(float(dist[p, q]), 3)))
print("interior local maxima near first b-max:", lm)
