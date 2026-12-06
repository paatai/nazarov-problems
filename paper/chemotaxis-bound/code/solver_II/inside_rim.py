"""Ring data: compare sup over |x|<r1 - delta (several delta, incl. delta=0) with the global sup, over time t >= T/2."""
import sys
import numpy as np
import numba as nb
from radial_fp import R1, build_faces, operator, factor, solve


@nb.njit(cache=True)
def run_masked(cp, inv, lw, Q0, nsteps, gs, dens, lims, rec):
    N = Q0.shape[0]
    Q = Q0.copy()
    Y1 = np.empty(N)
    rhs = np.empty(N)
    Y2 = np.empty(N)
    nrec = nsteps // rec + 1
    nl = lims.shape[0]
    out = np.zeros((nrec, nl + 1))
    am = np.zeros(nrec, dtype=np.int64)
    fac = (1.0 - gs) / gs
    for n in range(nsteps):
        for i in range(N):
            rhs[i] = Q[i]
        solve(cp, inv, lw, 0, rhs, Y1)
        for i in range(N):
            rhs[i] = Q[i] + fac * (Y1[i] - Q[i])
        solve(cp, inv, lw, 0, rhs, Y2)
        for i in range(N):
            Q[i] = Y2[i]
        if (n + 1) % rec == 0:
            j = (n + 1) // rec
            best = -1.0
            for i in range(N):
                s = Q[i] * dens[i]
                if s > best:
                    best = s
                    am[j] = i
                for l in range(nl):
                    if i < lims[l] and s > out[j, l]:
                        out[j, l] = s
            out[j, nl] = best
    return out, am


def main(g, T=1.0, cfar=1.0, dt_fac=0.02, t_end_sig=10.0):
    ell = np.sqrt(1.0 + T * (g - 8.0) / 2.0)
    sig = np.sqrt(32.0 * (ell ** 4 - 1.0) / ((g - 16.0) * (g - 8.0) ** 2))
    faces = build_faces(g, ell + 10.0 + 4.0 * np.sqrt(T), h_far=cfar * g ** -0.5)
    c, hc, lo, di, up, ang = operator(faces, g)
    dt = dt_fac * sig
    nsteps = int(np.ceil((T + t_end_sig * sig) / dt))
    gs = 1.0 - 1.0 / np.sqrt(2.0)
    cp, inv, lw = factor(lo, di, up, ang, 0, gs * dt)
    Q0 = np.zeros(c.size)
    Q0[int(np.searchsorted(faces, ell) - 1)] = 1.0
    dens = 1.0 / (2.0 * np.pi * c * hc)
    deltas = [0.0, 0.01, 0.03, 0.1, 0.3]
    lims = np.array([int(np.searchsorted(faces, R1 - d + 1e-14) - 1) if d > 0 else int(np.searchsorted(faces, R1 - 1e-14))
                     for d in deltas], dtype=np.int64)
    out, am = run_masked(cp, inv, lw, Q0, nsteps, gs, dens, lims, 1)
    tt = dt * np.arange(out.shape[0])
    m = tt >= 0.5 * T
    peaks = out[m].max(axis=0)
    jg = int(np.argmax(np.where(m, out[:, -1], -1)))
    print(f"gamma={g:.0e} T={T} global peak={peaks[-1]:.4f} at t={tt[jg]:.4f} r={c[am[jg]]:.5f} (r1={R1:.5f})")
    for d, p, L in zip(deltas, peaks[:-1], lims):
        print(f"   sup over cells with center < r1-{d}: {p:.4f}  (ratio {p/peaks[-1]:.4f}; last cell center {c[L-1]:.5f})")


if __name__ == "__main__":
    main(float(sys.argv[1]))
