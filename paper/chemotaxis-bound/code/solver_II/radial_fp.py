"""Independent (auditor) solver for d_t rho = Lap rho - div(rho grad H), H = flat-top potential (4.11), in R^2.

Unknowns: Q_{k,i} = mass of angular Fourier mode k in radial cell i (q_k = 2 pi r rho_k is the density per unit r).
Radial operator in the form  d_t q = d_r( d_r q - psi' q ) - (k^2/r^2) q,  psi = log r + H  (equilibrium q ~ r e^H).
Space: finite volumes with Scharfetter-Gummel fluxes (exact discrete equilibrium, positive coefficients).
Time: 2-stage L-stable SDIRK (Alexander), constant dt, pre-factorised tridiagonal systems (numba).
Initial data: unit mass in the cell containing ell (ring: k=0 only; point at (ell,0): every mode starts equal).
Output: max over cells (and phi=0 for point data) of the cell-average density, as a function of time.
"""
import numpy as np
import numba as nb

R1 = 2.0 ** -0.5


def H_of(r, g):
    r = np.asarray(r, dtype=float)
    out = np.empty_like(r)
    a = r < R1
    b = (r >= R1) & (r < 1.0)
    c = r >= 1.0
    out[a] = g / 8.0 * (1.0 - np.log(2.0))
    out[b] = g / 4.0 * (np.log(r[b]) + 1.0 - r[b] ** 2)
    out[c] = -g / 4.0 * np.log(r[c])
    return out


def Bern(x):
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    m = np.abs(x) > 1e-12
    out[m] = x[m] / np.expm1(x[m])
    return out


def build_faces(g, Rmax, hmin_fac=0.05, ratio=1.03, h_in=0.004, h_mid=0.002, h_near=0.005, h_far=0.02):
    hmin = hmin_fac * g ** -0.5

    def cap(r):
        if r < R1:
            return h_in
        if r < 1.0:
            return h_mid
        if r < 3.0:
            return h_near
        return h_far

    inner = [R1]
    h = hmin
    while inner[-1] > 0:
        inner.append(inner[-1] - h)
        h = min(h * ratio, cap(inner[-1]))
    inner = np.array(inner[::-1])
    inner = R1 - (R1 - inner) * R1 / (R1 - inner[0])  # rescale so that the first face is exactly 0
    outer = [R1]
    h = hmin
    while outer[-1] < Rmax:
        outer.append(outer[-1] + h)
        h = min(h * ratio, cap(outer[-1]))
    faces = np.concatenate([inner, np.array(outer[1:])])
    faces[0] = 0.0
    return faces


def operator(faces, g, flux="hybrid", r_switch=1.5, pe_max=1.8):
    c = 0.5 * (faces[1:] + faces[:-1])
    hc = faces[1:] - faces[:-1]
    psi = np.log(c) + H_of(c, g)
    d = c[1:] - c[:-1]
    dl = psi[1:] - psi[:-1]
    Bm = Bern(-dl)
    Bp = Bern(dl)
    if flux == "hybrid":
        # central fluxes (B truncated at first order: no numerical diffusion) in the far field where they stay positive
        m = (c[:-1] > r_switch) & (np.abs(dl) <= pe_max)
        Bm[m] = 1.0 + dl[m] / 2.0
        Bp[m] = 1.0 - dl[m] / 2.0
    N = c.size
    lo = np.zeros(N)
    di = np.zeros(N)
    up = np.zeros(N)
    # J_i (face between i and i+1) = (Bm_i Q_i/h_i - Bp_i Q_{i+1}/h_{i+1}) / d_i ;  dQ_i/dt = J_{i-1} - J_i
    di[:-1] -= Bm / (d * hc[:-1])
    up[:-1] += Bp / (d * hc[1:])
    di[1:] -= Bp / (d * hc[1:])
    lo[1:] += Bm / (d * hc[:-1])
    with np.errstate(divide="ignore"):
        ang = np.log(faces[1:] / faces[:-1]) / (c * hc)
    ang[0] = np.inf
    return c, hc, lo, di, up, ang


@nb.njit(cache=True)
def factor(lo, di, up, ang, K, a):
    """LU (Thomas) factors of M_k = I - a*(A - k^2 diag(ang)) for k = 0..K."""
    N = di.shape[0]
    cp = np.empty((K + 1, N))
    inv = np.empty((K + 1, N))
    lw = -a * lo
    uw = -a * up
    for k in range(K + 1):
        for i in range(N):
            if k > 0 and i == 0:
                bb = 1e300
            else:
                bb = 1.0 - a * di[i] + (a * k * k * ang[i] if k > 0 else 0.0)
            if i == 0:
                den = bb
            else:
                den = bb - lw[i] * cp[k, i - 1]
            inv[k, i] = 1.0 / den
            cp[k, i] = uw[i] / den
    return cp, inv, lw


@nb.njit(cache=True)
def solve(cp, inv, lw, k, rhs, out):
    N = rhs.shape[0]
    out[0] = rhs[0] * inv[k, 0]
    for i in range(1, N):
        out[i] = (rhs[i] - lw[i] * out[i - 1]) * inv[k, i]
    for i in range(N - 2, -1, -1):
        out[i] = out[i] - cp[k, i] * out[i + 1]


@nb.njit(cache=True)
def run_sdirk(cp, inv, lw, Q0, nsteps, gs, wts, dens, record_every):
    """Q0: (K+1, N) initial masses. Returns max-density series and argmax cell, and the final state."""
    K1, N = Q0.shape
    Q = Q0.copy()
    Y1 = np.empty(N)
    rhs = np.empty(N)
    Y2 = np.empty(N)
    nrec = nsteps // record_every + 1
    mx = np.zeros(nrec)
    am = np.zeros(nrec, dtype=np.int64)
    S = np.zeros(N)
    fac = (1.0 - gs) / gs
    for n in range(nsteps):
        for k in range(K1):
            for i in range(N):
                rhs[i] = Q[k, i]
            solve(cp, inv, lw, k, rhs, Y1)
            for i in range(N):
                rhs[i] = Q[k, i] + fac * (Y1[i] - Q[k, i])
            solve(cp, inv, lw, k, rhs, Y2)
            for i in range(N):
                Q[k, i] = Y2[i]
        if (n + 1) % record_every == 0:
            j = (n + 1) // record_every
            best = -1e300
            ib = 0
            for i in range(N):
                s = 0.0
                for k in range(K1):
                    s += wts[k] * Q[k, i]
                s *= dens[i]
                if s > best:
                    best = s
                    ib = i
            mx[j] = best
            am[j] = ib
    return mx, am, Q


def equilibrium_max(g):
    """max of e^H / ||e^H||_1 = 1 / (2 pi int_0^inf r e^{H(r)-H(0)} dr)."""
    from scipy.integrate import quad
    H0 = g / 8.0 * (1.0 - np.log(2.0))
    I0 = R1 ** 2 / 2.0
    f = lambda r: r * np.exp(g / 4.0 * (np.log(r) + 1.0 - r * r) - H0)
    I1 = quad(f, R1, 1.0, points=[R1 + 1.0 / np.sqrt(g)], limit=200, epsabs=0, epsrel=1e-12)[0]
    I2 = np.exp(-H0) / (g / 4.0 - 2.0) if g > 8 else np.inf
    return 1.0 / (2.0 * np.pi * (I0 + I1 + I2))


def simulate(g, T=1.0, K=0, dt_fac=0.01, t_end_sig=30.0, rec=1, grid=None, far_pad=10.0, verbose=False,
             flux="hybrid", cfar=None):
    ell = np.sqrt(1.0 + T * (g - 8.0) / 2.0)
    sig = np.sqrt(32.0 * (ell ** 4 - 1.0) / ((g - 16.0) * (g - 8.0) ** 2))
    Rmax = ell + far_pad + 4.0 * np.sqrt(T)
    grid = dict(grid or {})
    if cfar is not None:
        grid["h_far"] = cfar * g ** -0.5
    faces = build_faces(g, Rmax, **grid)
    c, hc, lo, di, up, ang = operator(faces, g, flux=flux)
    N = c.size
    dt = dt_fac * sig
    t_end = T + t_end_sig * sig
    nsteps = int(np.ceil(t_end / dt))
    gs = 1.0 - 1.0 / np.sqrt(2.0)
    cp, inv, lw = factor(lo, di, up, ang, K, gs * dt)
    i0 = int(np.searchsorted(faces, ell) - 1)
    Q0 = np.zeros((K + 1, N))
    Q0[:, i0] = 1.0
    wts = np.where(np.arange(K + 1) == 0, 1.0, 2.0)
    dens = 1.0 / (2.0 * np.pi * c * hc)
    mx, am, Q = run_sdirk(cp, inv, lw, Q0, nsteps, gs, wts, dens, rec)
    tt = dt * rec * np.arange(mx.size)
    mask = tt >= 0.5 * T
    j = int(np.argmax(np.where(mask, mx, -1.0)))
    out = dict(gamma=g, T=T, K=K, N=N, dt=dt, sigma=sig, ell=ell, peak=mx[j], t_peak=tt[j], r_peak=c[am[j]],
               mass=Q[0].sum(), tt=tt, mx=mx, last=mx[-1])
    if verbose:
        print(out["gamma"], out["peak"], out["t_peak"], out["r_peak"], N, nsteps)
    return out


if __name__ == "__main__":
    import sys
    import time
    g = float(sys.argv[1]) if len(sys.argv) > 1 else 1e3
    t0 = time.time()
    o = simulate(g)
    print(f"gamma={g:.3g} ring peak={o['peak']:.5f} t={o['t_peak']:.4f} r={o['r_peak']:.4f} N={o['N']} "
          f"mass={o['mass']:.12f} eq={equilibrium_max(g):.4f} ({time.time()-t0:.1f}s)")
