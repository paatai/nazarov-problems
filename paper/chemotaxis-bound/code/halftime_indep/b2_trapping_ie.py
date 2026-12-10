# Hostile audit G -- evidence only (not proof).
# Lemma B2 (trapping) by implicit-Euler time stepping of the Scharfetter-Gummel radial
# Fokker-Planck scheme (an M-matrix scheme: positive, mass preserving), robust for large gamma.
#   dn/dt = d/dr( dn/dr - V'(r) n ),  V = H + log r,  n = radial mass density of |X_t|.
import numpy as np
from scipy.linalg import solve_banded

r1 = 2 ** -0.5


def H(r, g):
    r = np.asarray(r, float)
    out = np.empty_like(r)
    a = r < r1
    b = (r >= r1) & (r < 1)
    c = r >= 1
    out[a] = g / 8 * (1 - np.log(2))
    out[b] = g / 4 * (np.log(r[b]) + 1 - r[b] ** 2)
    out[c] = -g / 4 * np.log(r[c])
    return out


def Bfun(x):
    x = np.asarray(x, float)
    out = np.ones_like(x)
    m = np.abs(x) > 1e-12
    out[m] = x[m] / np.expm1(x[m])
    return out


def operator(g, h, R):
    N = int(round(R / h))
    r = (np.arange(N) + 0.5) * h
    V = H(r, g) + np.log(r)
    dV = np.diff(V)
    up = Bfun(dV) / h ** 2          # A[i, i+1]
    lo = Bfun(-dV) / h ** 2         # A[i+1, i]
    diag = np.zeros(N)
    diag[:-1] -= lo
    diag[1:] -= up
    return r, V, up, lo, diag


def run(g, h, R, r_start, dt, t_out):
    r, V, up, lo, diag = operator(g, h, R)
    N = len(r)
    ab = np.zeros((3, N))
    ab[0, 1:] = -dt * up
    ab[1, :] = 1 - dt * diag
    ab[2, :-1] = -dt * lo
    n = np.zeros(N)
    i0 = int(np.argmin(np.abs(r - r_start)))
    n[i0] = 1.0 / h
    t = 0.0
    res = {}
    k = 0
    t_out = sorted(t_out)
    while k < len(t_out):
        n = solve_banded((1, 1), ab, n)
        t += dt
        if t >= t_out[k] - 1e-12:
            res[t_out[k]] = (n[r < 0.5].sum() * h, n.sum() * h, n.min())
            k += 1
    return r[i0], res


if __name__ == "__main__":
    out_t = [0.25, 0.5, 0.6, 0.75, 1.0, 1.5, 2.0, 3.0, 5.0]
    for g, h, dt in ((1000.0, 1e-3, 2e-4), (4000.0, 5e-4, 1e-4), (1e4, 3e-4, 5e-5)):
        for rs in (1.0, 1.5, 3.0):
            R = max(3.0, rs + 2.0)
            r0, res = run(g, h, R, rs, dt, out_t)
            phis = [res[t][0] for t in out_t]
            masses = [res[t][1] for t in out_t]
            mins = [res[t][2] for t in out_t]
            print(f"gamma={g:g} h={h} dt={dt} start r={r0:.4f}: mass in [{min(masses):.6f},{max(masses):.6f}], "
                  f"min density {min(mins):.2e}")
            print("    P(|X_u|<1/2):", " ".join(f"u={t}:{p:.4f}" for t, p in zip(out_t, phis)))
