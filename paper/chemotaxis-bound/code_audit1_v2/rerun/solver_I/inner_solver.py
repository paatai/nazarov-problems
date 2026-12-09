"""Hybrid solver for the flat-top Fokker-Planck flow  rho_t = Lap rho - div(rho grad H),  H from (4.11).

Far field (r >= 1) is exact: Y = R^2/2 is BESQ with delta = 2 - gamma/4, so the hitting time of 0 from
y0 = l^2/2 is y0/(2 Gamma_nu), nu = gamma/8, and the hitting time of r = Rb is that minus an independent copy of
the (tiny, concentrated) hitting time of 0 from Rb^2/2.  We use J(t) = f_{T0}(t + E S_b) as influx density at r = Rb.
Angle at arrival: N(0, V), V = (4/gamma) log(l^2/Rb^2) (mean conditional variance; relative fluctuation O((gamma log)^-1/2)).

Inner region r in [0, Rb]: finite volumes, Scharfetter-Gummel fluxes (exact discrete equilibrium e^H),
angular Fourier modes k = 0..K (each mode a tridiagonal system), BDF2 in time.
Returns sup_{t in window, r} rho(r, theta=0, t) for point data (K>0) and ring data (K=0).
Evidence only."""
import numpy as np
import numba as nb
from scipy.special import gammaln

R1 = 2 ** -0.5


def H_of_r(r, gamma):
    r = np.asarray(r, dtype=float)
    out = np.empty_like(r)
    m1 = r < R1
    m2 = (r >= R1) & (r < 1)
    m3 = r >= 1
    out[m1] = gamma / 8 * (1 - np.log(2))
    out[m2] = gamma / 4 * (np.log(r[m2]) + 1 - r[m2] ** 2)
    out[m3] = -gamma / 4 * np.log(r[m3])
    return out


def make_grid(gamma, Rb=1.5, hmin_fac=0.05, ratio=1.02, hmax=0.01):
    hmin = hmin_fac * gamma ** -0.5
    # faces outward from R1
    out = [R1]
    h = hmin
    while out[-1] < Rb:
        out.append(out[-1] + h)
        h = min(h * ratio, hmax)
    out = np.array(out)
    out = R1 + (out - R1) * (Rb - R1) / (out[-1] - R1)
    inn = [R1]
    h = hmin
    while inn[-1] > 0:
        inn.append(inn[-1] - h)
        h = min(h * ratio, hmax)
    inn = np.array(inn)
    inn = R1 - (R1 - inn) * R1 / (R1 - inn[-1])
    faces = np.concatenate([inn[::-1], out[1:]])
    faces[0] = 0.0
    return faces


def log_fT0(t, y0, nu):
    # density of T0 = y0/(2 Gamma_nu)
    t = np.asarray(t, dtype=float)
    res = np.full_like(t, -np.inf)
    m = t > 0
    x = y0 / (2 * t[m])
    res[m] = (nu - 1) * np.log(x) - x - gammaln(nu) + np.log(y0 / (2 * t[m] ** 2))
    return res


def Bfun(x):
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    small = np.abs(x) < 1e-8
    out[small] = 1 - x[small] / 2
    xs = x[~small]
    out[~small] = xs / np.expm1(xs)
    return out


@nb.njit(cache=True)
def evolve(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, dirichlet0):
    """BDF2; lo/di/up: k-independent parts of tridiagonal operator A (V drho/dt = A rho + source).
    For mode k the diagonal gets -k^2 L_i.  Source on last cell: J(t_n) * phik[k].
    Returns time series of max_i sum_k w_k rho_k,i  and of the radial profile at the argmax time."""
    K = phik.shape[0]
    N = Vol.shape[0]
    rho = np.zeros((K, N))
    rho_old = np.zeros((K, N))
    maxser = np.zeros(nsteps)
    argr = np.zeros(nsteps, dtype=np.int64)
    a = np.empty(N)
    b = np.empty(N)
    c = np.empty(N)
    rhs = np.empty(N)
    cp = np.empty(N)
    dp = np.empty(N)
    best = -1.0
    best_prof = np.zeros(N)
    for n in range(nsteps):
        bdf2 = n > 0
        for k in range(K):
            kk = float(k * k)
            for i in range(N):
                if bdf2:
                    m = 1.5 * Vol[i] / dt
                    rhs[i] = Vol[i] * (2.0 * rho[k, i] - 0.5 * rho_old[k, i]) / dt
                else:
                    m = Vol[i] / dt
                    rhs[i] = Vol[i] * rho[k, i] / dt
                a[i] = -lo[i]
                b[i] = m - di[i] + kk * Lc[i]
                c[i] = -up[i]
            rhs[N - 1] += Jt[n] * phik[k]
            if k > 0 and dirichlet0:
                b[0] = 1e30
            # Thomas
            cp[0] = c[0] / b[0]
            dp[0] = rhs[0] / b[0]
            for i in range(1, N):
                den = b[i] - a[i] * cp[i - 1]
                cp[i] = c[i] / den
                dp[i] = (rhs[i] - a[i] * dp[i - 1]) / den
            for i in range(N):
                rho_old[k, i] = rho[k, i]
            rho[k, N - 1] = dp[N - 1]
            for i in range(N - 2, -1, -1):
                rho[k, i] = dp[i] - cp[i] * rho[k, i + 1]
        mx = -1.0
        im = 0
        for i in range(N):
            s = 0.0
            for k in range(K):
                s += w[k] * rho[k, i]
            if s > mx:
                mx = s
                im = i
        maxser[n] = mx
        argr[n] = im
        if mx > best:
            best = mx
            for i in range(N):
                s = 0.0
                for k in range(K):
                    s += w[k] * rho[k, i]
                best_prof[i] = s
    return maxser, argr, best_prof


def run(gamma, Tmean=1.0, K=0, Rb=1.5, dt_fac=1 / 200.0, t_before=8.0, t_after=30.0, grid_kw=None, Vscale=1.0,
        return_profile=False):
    """Data: unit mass at distance l (ring if K == 0, point if K > 0) with E T_1 = Tmean."""
    grid_kw = grid_kw or {}
    faces = make_grid(gamma, Rb=Rb, **grid_kw)
    rc = 0.5 * (faces[1:] + faces[:-1])
    Vol = 0.5 * (faces[1:] ** 2 - faces[:-1] ** 2)
    with np.errstate(divide="ignore"):
        Lc = np.log(faces[1:] / np.maximum(faces[:-1], 1e-300))
    Lc[0] = 0.0
    Hc = H_of_r(rc, gamma)
    d = rc[1:] - rc[:-1]
    dH = Hc[1:] - Hc[:-1]
    aa = Bfun(-dH) / d  # j_{i+1/2} = aa rho_i - cc rho_{i+1}
    cc = Bfun(dH) / d
    N = rc.size
    rf = faces[1:-1]  # interior faces i+1/2, i=0..N-2
    lo = np.zeros(N)
    di = np.zeros(N)
    up = np.zeros(N)
    # V drho_i/dt = r_{i-1/2}(aa_{i-1} rho_{i-1} - cc_{i-1} rho_i) - r_{i+1/2}(aa_i rho_i - cc_i rho_{i+1})
    lo[1:] = rf * aa
    di[1:] -= rf * cc
    di[:-1] -= rf * aa
    up[:-1] = rf * cc
    ell2 = 1.0 + Tmean * (gamma - 8.0) / 2.0
    y0 = ell2 / 2
    nu = gamma / 8
    ESb = 2 * Rb ** 2 / (gamma - 8)
    sig = np.sqrt(32 * (ell2 ** 2 - 1) / ((gamma - 16) * (gamma - 8) ** 2))
    t0 = Tmean - t_before * sig
    dt = sig * dt_fac
    nsteps = int((t_before + t_after) * sig / dt)
    tgrid = t0 + dt * np.arange(1, nsteps + 1)
    Jt = np.exp(log_fT0(tgrid + ESb, y0, nu))
    if K > 0:
        V = Vscale * 4 / gamma * np.log(ell2 / Rb ** 2)
        ks = np.arange(K + 1)
        phik = np.exp(-V * ks ** 2 / 2) / (2 * np.pi)
        w = np.where(ks == 0, 1.0, 2.0)
    else:
        V = np.inf
        phik = np.array([1 / (2 * np.pi)])
        w = np.array([1.0])
    maxser, argr, prof = evolve(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, True)
    i = int(np.argmax(maxser))
    out = dict(gamma=gamma, peak=maxser[i], t_peak=tgrid[i], r_peak=rc[argr[i]], sigma=sig, V=V, N=N,
               mass_in=np.sum(Jt) * dt, ell2=ell2)
    if return_profile:
        out.update(rc=rc, prof=prof, tgrid=tgrid, maxser=maxser, Jt=Jt)
    return out


if __name__ == "__main__":
    import sys
    for g in [1e3, 1e4, 1e5, 1e6]:
        o = run(g, K=0)
        print(f"ring  gamma={g:.0e} peak={o['peak']:.4f} peak/g^.25={o['peak'] / g ** .25:.4f} "
              f"t_peak={o['t_peak']:.4f} r_peak={o['r_peak']:.4f} N={o['N']} mass={o['mass_in']:.4f}")
        sys.stdout.flush()
