"""Direct full-domain solver (no far-field approximation) used to validate inner_solver.py.
Same finite-volume / Scharfetter-Gummel / Fourier-mode / BDF2 scheme on r in [0, Rmax] with zero-flux outer boundary.
Initial data: unit mass in a thin ring (K = 0) or a thin polar cell (K > 0: every Fourier mode starts equal),
located at radius ell (cell containing ell). Evidence only."""
import numpy as np
from inner_solver import H_of_r, Bfun, evolve, R1


def make_full_grid(gamma, ell, Rmax, hmin_fac=0.05, ratio=1.02, hmax_in=0.01, hfar=0.01):
    hmin = hmin_fac * gamma ** -0.5
    inn = [R1]
    h = hmin
    while inn[-1] > 0:
        inn.append(inn[-1] - h)
        h = min(h * ratio, hmax_in)
    inn = np.array(inn)
    inn = R1 - (R1 - inn) * R1 / (R1 - inn[-1])
    out = [R1]
    h = hmin
    while out[-1] < Rmax:
        out.append(out[-1] + h)
        h = min(h * ratio, hfar)
    out = np.array(out)
    faces = np.concatenate([inn[::-1], out[1:]])
    faces[0] = 0.0
    return faces


def run_full(gamma, Tmean=1.0, K=0, dt_fac=1 / 200.0, t_after=30.0, **gk):
    ell2 = 1.0 + Tmean * (gamma - 8.0) / 2.0
    ell = np.sqrt(ell2)
    sig = np.sqrt(32 * (ell2 ** 2 - 1) / ((gamma - 16) * (gamma - 8) ** 2))
    Rmax = ell + 8.0
    faces = make_full_grid(gamma, ell, Rmax, **gk)
    rc = 0.5 * (faces[1:] + faces[:-1])
    Vol = 0.5 * (faces[1:] ** 2 - faces[:-1] ** 2)
    with np.errstate(divide="ignore"):
        Lc = np.log(faces[1:] / np.maximum(faces[:-1], 1e-300))
    Lc[0] = 0.0
    Hc = H_of_r(rc, gamma)
    d = rc[1:] - rc[:-1]
    dH = Hc[1:] - Hc[:-1]
    aa = Bfun(-dH) / d
    cc = Bfun(dH) / d
    N = rc.size
    rf = faces[1:-1]
    lo = np.zeros(N); di = np.zeros(N); up = np.zeros(N)
    lo[1:] = rf * aa
    di[1:] -= rf * cc
    di[:-1] -= rf * aa
    up[:-1] = rf * cc
    i0 = int(np.searchsorted(faces, ell) - 1)
    dt = sig * dt_fac
    tend = Tmean + t_after * sig
    nsteps = int(tend / dt)
    tgrid = dt * np.arange(1, nsteps + 1)
    # initial condition through a one-off source at the first step: use Jt as delta at step 0
    Kp = max(K, 0) + 1
    phik = np.ones(Kp) / (2 * np.pi)  # point: delta in angle -> all modes 1/(2 pi); ring: mode 0 only
    w = np.where(np.arange(Kp) == 0, 1.0, 2.0)
    # put mass in cell i0 by modifying evolve: emulate with source on cell i0 during first step
    Jt = np.zeros(nsteps)
    Jt[0] = 1.0 / dt
    # evolve() injects at the last cell; reorder arrays so that cell i0 is "last" is not possible -> local copy
    maxser, argr = evolve_src(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, i0)
    # only consider t >= 0.5 * Tmean (exclude the initial point source itself)
    mask = tgrid >= 0.5 * Tmean
    j = int(np.argmax(np.where(mask, maxser, -1)))
    return dict(gamma=gamma, peak=maxser[j], t_peak=tgrid[j], r_peak=rc[argr[j]], N=N, sigma=sig)


import numba as nb


@nb.njit(cache=True)
def evolve_src(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, isrc):
    K = phik.shape[0]
    N = Vol.shape[0]
    rho = np.zeros((K, N))
    rho_old = np.zeros((K, N))
    maxser = np.zeros(nsteps)
    argr = np.zeros(nsteps, dtype=np.int64)
    a = np.empty(N); b = np.empty(N); c = np.empty(N); rhs = np.empty(N)
    cp = np.empty(N); dp = np.empty(N)
    for n in range(nsteps):
        bdf2 = n > 1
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
            rhs[isrc] += Jt[n] * phik[k]
            if k > 0:
                b[0] = 1e30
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
    return maxser, argr


if __name__ == "__main__":
    import warnings
    warnings.filterwarnings("ignore")
    from inner_solver import run
    for g in [400.0, 1000.0, 3000.0]:
        of = run_full(g, K=0)
        oh = run(g, K=0)
        print(f"ring  gamma={g:.0f}: full peak={of['peak']:.4f} (t={of['t_peak']:.4f}, r={of['r_peak']:.4f})  "
              f"hybrid peak={oh['peak']:.4f} (t={oh['t_peak']:.4f})", flush=True)
    for g in [400.0, 1000.0]:
        ell2 = 1 + (g - 8) / 2
        V = 4 / g * np.log(ell2 / 2.25)
        K = int(np.ceil(8 / np.sqrt(V)))
        of = run_full(g, K=K)
        oh = run(g, K=K)
        print(f"point gamma={g:.0f} K={K}: full peak={of['peak']:.4f} (t={of['t_peak']:.4f}, r={of['r_peak']:.4f})  "
              f"hybrid peak={oh['peak']:.4f} (t={oh['t_peak']:.4f})", flush=True)
