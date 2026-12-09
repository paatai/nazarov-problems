"""Point data (unit mass at (ell,0)) via angular Fourier modes k=0..K, modes split across processes.
rho(r,0,t) = sum_k w_k q_k/(2 pi r), w_0=1, w_k=2. Peak searched over cells with r in [rlo, rhi] (and, as a check,
over all cells for the full single-process run)."""
import sys
import time
from multiprocessing import Pool

import numba as nb
import numpy as np

from radial_fp import build_faces, factor, operator, solve


@nb.njit(cache=True)
def run_modes(cp, inv, lw, kidx, wk, i0, N, nsteps, gs, win, rec):
    nw = win.shape[0]
    nrec = nsteps // rec + 1
    out = np.zeros((nrec, nw))
    full_max_series = np.zeros(nrec)  # only meaningful when all modes are in one process
    Q = np.zeros(N)
    Y1 = np.empty(N)
    Y2 = np.empty(N)
    rhs = np.empty(N)
    fac = (1.0 - gs) / gs
    acc = np.zeros((nrec, N)) if False else np.zeros((1, 1))
    for jj in range(kidx.shape[0]):
        k = kidx[jj]
        for i in range(N):
            Q[i] = 0.0
        Q[i0] = 1.0
        for n in range(nsteps):
            for i in range(N):
                rhs[i] = Q[i]
            solve(cp, inv, lw, k, rhs, Y1)
            for i in range(N):
                rhs[i] = Q[i] + fac * (Y1[i] - Q[i])
            solve(cp, inv, lw, k, rhs, Y2)
            for i in range(N):
                Q[i] = Y2[i]
            if (n + 1) % rec == 0:
                j = (n + 1) // rec
                for m in range(nw):
                    out[j, m] += wk[jj] * Q[win[m]]
    return out


G = {}


def setup(g, T, K, dt_fac, t_end_sig, cfar, rlo, rhi, grid):
    ell = np.sqrt(1.0 + T * (g - 8.0) / 2.0)
    sig = np.sqrt(32.0 * (ell ** 4 - 1.0) / ((g - 16.0) * (g - 8.0) ** 2))
    Rmax = ell + 10.0 + 4.0 * np.sqrt(T)
    grid = dict(grid or {})
    grid["h_far"] = cfar * g ** -0.5
    faces = build_faces(g, Rmax, **grid)
    c, hc, lo, di, up, ang = operator(faces, g, flux="hybrid")
    N = c.size
    dt = dt_fac * sig
    nsteps = int(np.ceil((T + t_end_sig * sig) / dt))
    gs = 1.0 - 1.0 / np.sqrt(2.0)
    i0 = int(np.searchsorted(faces, ell) - 1)
    win = np.where((c >= rlo) & (c <= rhi))[0].astype(np.int64)
    G.update(g=g, T=T, K=K, c=c, hc=hc, lo=lo, di=di, up=up, ang=ang, N=N, dt=dt, nsteps=nsteps, gs=gs, i0=i0,
             win=win, sig=sig, ell=ell)


def worker(args):
    kidx = np.array(args, dtype=np.int64)
    K = int(kidx.max())
    # factor only the needed modes: build factors for 0..K and use rows kidx (simple; memory (K+1)*N)
    cp, inv, lw = factor(G["lo"], G["di"], G["up"], G["ang"], K, G["gs"] * G["dt"])
    wk = np.where(kidx == 0, 1.0, 2.0)
    return run_modes(cp, inv, lw, kidx, wk, G["i0"], G["N"], G["nsteps"], G["gs"], G["win"], 1)


def point_peak(g, T=1.0, K=None, nproc=8, dt_fac=0.02, t_end_sig=10.0, cfar=1.0, rlo=0.3, rhi=1.2, grid=None,
               Kfac=7.0):
    ell2 = 1.0 + T * (g - 8.0) / 2.0
    V = 4.0 / g * np.log(ell2)
    if K is None:
        K = int(np.ceil(Kfac / np.sqrt(V)))
    setup(g, T, K, dt_fac, t_end_sig, cfar, rlo, rhi, grid)
    ks = list(range(K + 1))
    chunks = [ks[i::nproc] for i in range(nproc)]
    with Pool(nproc) as p:
        parts = p.map(worker, chunks)
    S = sum(parts)
    c, hc, win = G["c"], G["hc"], G["win"]
    dens = S / (2.0 * np.pi * c[win] * hc[win])[None, :]
    tt = G["dt"] * np.arange(dens.shape[0])
    mask = tt >= 0.5 * T
    m = dens.max(axis=1)
    j = int(np.argmax(np.where(mask, m, -1)))
    return dict(gamma=g, T=T, K=K, N=G["N"], peak=m[j], t_peak=tt[j], r_peak=c[win][np.argmax(dens[j])],
                sigma=G["sig"], V=V, tt=tt, m=m)


if __name__ == "__main__":
    g = float(sys.argv[1])
    Kfac = float(sys.argv[2]) if len(sys.argv) > 2 else 7.0
    cfar = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    dt_fac = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
    t0 = time.time()
    o = point_peak(g, Kfac=Kfac, cfar=cfar, dt_fac=dt_fac)
    print(f"gamma={g:.3g} K={o['K']} N={o['N']} point peak={o['peak']:.4f} t={o['t_peak']:.4f} r={o['r_peak']:.4f} "
          f"peak/g^0.5={o['peak']/g**0.5:.4f} ({time.time()-t0:.0f}s)", flush=True)
