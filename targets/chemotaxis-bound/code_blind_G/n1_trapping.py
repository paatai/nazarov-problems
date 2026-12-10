"""N1 (evidence only): trapping for the flat-top flow (statement R2).

Radial Fokker-Planck equation for R=|X|, dR = b(R)dt + sqrt2 dB, b = 1/r + H'(r),
written for the radial mass density m(r,t) (= 2 pi r rho):  m_t = (m_r - V' m)_r,  V = log r + H.
Finite volumes, Scharfetter-Gummel fluxes (exact discrete equilibrium r e^H), implicit Euler,
reflecting walls at 0 and Rmax.  Unit mass starts in the cell at r = 1.
Reports P(R_u < 1/2) for u in [1/2, U] and min_u P(R_u < 2) against 1 - 2^(2 - gamma/4).
"""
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


def bern(x):
    x = np.asarray(x, float)
    out = np.empty_like(x)
    small = np.abs(x) < 1e-8
    out[small] = 1 - x[small] / 2
    xs = x[~small]
    out[~small] = xs / np.expm1(xs)
    return out


def grid(g, Rmax):
    w = 0.05 * g ** -0.5
    faces = [0.0]
    r = 0.0
    while r < Rmax:
        if r < 0.45:
            h = 0.01
        elif r < 1.05:
            h = min(0.004, w) if abs(r - r1) > 0.05 else min(0.002, w)
        else:
            h = min(0.05, 0.004 * (1 + 0.5 * (r - 1.05) / 0.05))
        r += h
        faces.append(r)
    faces = np.array(faces)
    # put faces exactly at 1/2, 1 and 2
    for f in (0.5, 1.0, 2.0):
        k = np.argmin(np.abs(faces - f))
        faces[k] = f
    return np.unique(faces)


def run(g, U, dt, Rmax):
    f = grid(g, Rmax)
    c = 0.5 * (f[1:] + f[:-1])
    dr = np.diff(f)
    V = np.log(c) + H(c, g)
    h = np.diff(c)
    dV = np.diff(V)
    Bp = bern(-dV) / h  # coefficient of m_i in J_{i+1/2}
    Bm = bern(dV) / h   # coefficient of m_{i+1}
    n = len(c)
    # dM_i/dt = -(J_{i+1/2} - J_{i-1/2}),  m_i = M_i/dr_i
    ab = np.zeros((3, n))
    diag = np.zeros(n)
    up = np.zeros(n)
    lo = np.zeros(n)
    diag[:-1] += Bp / dr[:-1]
    up[1:] += -Bm / dr[1:]
    diag[1:] += Bm / dr[1:]
    lo[:-1] += -Bp / dr[:-1]
    ab[0, 1:] = dt * up[1:]
    ab[1, :] = 1 + dt * diag
    ab[2, :-1] = dt * lo[:-1]
    M = np.zeros(n)
    M[np.searchsorted(f, 1.0)] = 1.0  # cell [1, next face]
    i_half = np.searchsorted(f, 0.5)
    i_two = np.searchsorted(f, 2.0)
    t = 0.0
    out_half, out_two, times = [], [], []
    while t < U - 1e-12:
        M = solve_banded((1, 1), ab, M)
        t += dt
        times.append(t)
        out_half.append(M[:i_half].sum())
        out_two.append(M[:i_two].sum())
    times = np.array(times)
    out_half = np.array(out_half)
    out_two = np.array(out_two)
    eqm = np.exp(V) * dr
    eqm /= eqm.sum()
    return times, out_half, out_two, eqm[:i_half].sum(), M.sum()


if __name__ == "__main__":
    print("gamma  min_{u>=1/2}P(R<1/2)  P(R_{U}<1/2)  pi(B_1/2)  min_u P(R<2)  1-2^(2-g/4)  mass")
    for g, U, dt, Rmax in [(16, 40.0, 2e-3, 30.0), (32, 40.0, 2e-3, 12.0), (64, 40.0, 1e-3, 8.0),
                           (256, 20.0, 5e-4, 6.0), (1024, 10.0, 2.5e-4, 6.0)]:
        ts, ph, p2, pih, mass = run(g, U, dt, Rmax)
        sel = ts >= 0.5
        print(f"{g:5d}  {ph[sel].min():.4f} (at u={ts[sel][np.argmin(ph[sel])]:.2f})  {ph[-1]:.4f}"
              f"  {pih:.4f}  {p2.min():.6f}  {1 - 2 ** (2 - g / 4):.6f}  {mass:.12f}")
