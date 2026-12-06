"""Extra diagnostics with the validated hybrid scheme (inner_solver.py):
 (1) T-dependence of the peak (ring and point data);
 (2) sup_t I_1(t)/(e^{-H(0)} ||rho_0||_1^2), where I_1 = int_{B_{r1}} |f - f~(r1)|^2 e^H dx
     = e^{-H(0)} int_{B_{r1}} |rho - rho~(r1)|^2 dx  (quantity bounded by Q_1 in the proof of Thm 6.2).
Evidence only."""
import numpy as np
import numba as nb
import warnings
from inner_solver import make_grid, H_of_r, Bfun, log_fT0, R1

warnings.filterwarnings("ignore")


@nb.njit(cache=True)
def evolve_I1(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, iface):
    """As inner_solver.evolve, but also returns the time series of
    I1 = 2 pi sum_{i < iface} Vol_i [ (rho_0,i - rho_0(r1))^2 + 2 sum_{k>=1} rho_k,i^2 ]   (cells inside r1)."""
    K = phik.shape[0]
    N = Vol.shape[0]
    rho = np.zeros((K, N))
    rho_old = np.zeros((K, N))
    maxser = np.zeros(nsteps)
    I1ser = np.zeros(nsteps)
    a = np.empty(N); b = np.empty(N); c = np.empty(N); rhs = np.empty(N)
    cp = np.empty(N); dp = np.empty(N)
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
        for i in range(N):
            s = 0.0
            for k in range(K):
                s += w[k] * rho[k, i]
            if s > mx:
                mx = s
        maxser[n] = mx
        rr1 = 0.5 * (rho[0, iface - 1] + rho[0, iface])
        tot = 0.0
        for i in range(iface):
            s = (rho[0, i] - rr1) ** 2
            for k in range(1, K):
                s += 2.0 * rho[k, i] ** 2
            tot += Vol[i] * s
        I1ser[n] = 2 * np.pi * tot
    return maxser, I1ser


def run2(gamma, Tmean=1.0, K=0, Rb=1.5, dt_fac=1 / 200.0, t_before=8.0, t_after=30.0):
    faces = make_grid(gamma, Rb=Rb)
    iface = int(np.argmin(np.abs(faces - R1)))  # cells 0..iface-1 lie in B_{r1}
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
        V = 4 / gamma * np.log(ell2 / Rb ** 2)
        ks = np.arange(K + 1)
        phik = np.exp(-V * ks ** 2 / 2) / (2 * np.pi)
        w = np.where(ks == 0, 1.0, 2.0)
    else:
        phik = np.array([1 / (2 * np.pi)])
        w = np.array([1.0])
    maxser, I1ser = evolve_I1(Vol, Lc, lo, di, up, Jt, phik, w, dt, nsteps, iface)
    return dict(peak=maxser.max(), I1max=I1ser.max(), t_peak=tgrid[np.argmax(maxser)], sigma=sig)


if __name__ == "__main__":
    print("(1) T-dependence")
    for g in [1e5, 1e6]:
        for T in [1.0, 4.0, 16.0]:
            o = run2(g, Tmean=T)
            print(f"  ring  gamma={g:.0e} T={T:4.0f} peak={o['peak']:.4f} peak*sqrt(T)/g^.25={o['peak'] * np.sqrt(T) / g ** .25:.4f}",
                  flush=True)
    for g in [1e5]:
        for T in [1.0, 4.0, 16.0]:
            ell2 = 1 + T * (g - 8) / 2
            V = 4 / g * np.log(ell2 / 2.25)
            K = int(np.ceil(8 / np.sqrt(V)))
            o = run2(g, Tmean=T, K=K)
            print(f"  point gamma={g:.0e} T={T:4.0f} peak={o['peak']:.3f} peak*T/g^.5={o['peak'] * T / g ** .5:.4f}", flush=True)
    print("(2) sup_t int_{B_r1} |rho - rho~(r1)|^2 dx  (normalized mass)")
    for g in [1e3, 1e4, 1e5, 1e6]:
        o = run2(g, K=0)
        print(f"  ring  gamma={g:.0e} I1max={o['I1max']:.4f}  I1max/g^.5={o['I1max'] / g ** .5:.5f}", flush=True)
    for g in [1e3, 1e4, 1e5]:
        ell2 = 1 + (g - 8) / 2
        V = 4 / g * np.log(ell2 / 2.25)
        K = int(np.ceil(8 / np.sqrt(V)))
        o = run2(g, K=K)
        print(f"  point gamma={g:.0e} I1max={o['I1max']:.4f}  I1max/g^.5={o['I1max'] / g ** .5:.5f}", flush=True)
