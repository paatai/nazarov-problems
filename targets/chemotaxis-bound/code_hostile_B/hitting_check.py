"""Hostile audit B: independent check of Lemma H (Girsanov bound (4.1) for the hitting density of the rim),
Lemma H(a),(c) (the constants 0.9 gamma), and Lemma E (E_1 sigma).

Backward Kolmogorov equation for u(t,x) = P_x(sigma <= t) on a reversible chain on [r1, Rmax]
(u = 1 at the node r1, reflecting at Rmax), geometric-mean conductances and trapezoid masses built from log m
(no overflow; not the code_B construction). Time stepping: BDF2 (implicit Euler start) with sparse LU.
Hitting density for every start x at once: f_x(t) = (L u(t))_x (semi-discrete identity).
Usage: python hitting_check.py"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

r1 = 2 ** -0.5


def Hrel(r, g):
    r = np.asarray(r, float)
    out = np.zeros_like(r)
    a = (r >= r1) & (r < 1)
    out[a] = g / 4 * (np.log(r[a]) + 1 - r[a] ** 2) - g / 8 * (1 - np.log(2))
    b = r >= 1
    out[b] = -g / 4 * np.log(r[b]) - g / 8 * (1 - np.log(2))
    return out


def build(g, fine, coarse, Rmax=1.5):
    s = g ** -0.5
    r = [r1]
    h = fine * s
    while r[-1] < Rmax:
        r.append(r[-1] + h)
        h = min(h * 1.02, coarse * s if r[-1] < 1.0 else max(coarse * s, 0.002))
    r = np.array(r)
    logm = np.log(r) + Hrel(r, g)
    hs = np.diff(r)
    logc = 0.5 * (logm[1:] + logm[:-1]) - np.log(hs)
    w = np.empty_like(r)
    w[1:-1] = 0.5 * (r[2:] - r[:-2])
    w[0] = 0.5 * hs[0]
    w[-1] = 0.5 * hs[-1]
    logM = logm + np.log(w)
    N = len(r)
    up = np.exp(logc - logM[:-1])     # rate i -> i+1
    dn = np.exp(logc - logM[1:])      # rate i+1 -> i
    # backward generator on interior nodes 1..N-1; node 0 enters as boundary value u0 = 1
    n = N - 1
    main = np.zeros(n)
    lower = np.zeros(n - 1)
    upper = np.zeros(n - 1)
    for k in range(n):          # node i = k+1
        i = k + 1
        main[k] -= dn[i - 1]     # to i-1
        if i - 1 >= 1:
            lower[k - 1] = dn[i - 1]
        if i <= N - 2:
            main[k] -= up[i]
            upper[k] = up[i]
    L = sp.diags([lower, main, upper], [-1, 0, 1], format="csc")
    bvec = np.zeros(n)
    bvec[0] = dn[0]              # rate node1 -> node0 times u0 = 1
    return r, logm, L, bvec


def run(g, fine, coarse, tmax, dt, record_times, xs_idx):
    r, logm, L, bvec = build(g, fine, coarse)
    n = L.shape[0]
    I = sp.identity(n, format="csc")
    lu1 = spla.splu((I - dt * L).tocsc())
    lu2 = spla.splu((I - (2 / 3) * dt * L).tocsc())
    u_prev = np.zeros(n)
    u = lu1.solve(u_prev + dt * bvec)
    t = dt
    rec = {}
    nsteps = int(round(tmax / dt))
    rt = sorted(record_times)
    j = 0
    F1 = []
    T1 = []
    for step in range(1, nsteps):
        u_new = lu2.solve((4 * u - u_prev) / 3 + (2 / 3) * dt * bvec)
        u_prev, u = u, u_new
        t += dt
        f = L @ u + bvec
        F1.append(f[xs_idx])
        T1.append(t)
        while j < len(rt) and t >= rt[j] - 1e-15:
            rec[rt[j]] = (t, f.copy())
            j += 1
    return r, logm, rec, np.array(T1), np.array(F1)


def rhs41(x, t, g, logm_x, logm_r1):
    d = x - r1
    return np.exp(0.5 * (logm_r1 - logm_x) + (g / 2 + 1) * t) * d / (2 * np.sqrt(np.pi) * t ** 1.5) * np.exp(-d * d / (4 * t))


if __name__ == "__main__":
    for g, fine, coarse, dtfac in ((35.0, 0.01, 0.05, 2e-3), (100.0, 0.01, 0.05, 2e-3), (1000.0, 0.01, 0.05, 2e-3),
                                   (1e4, 0.01, 0.05, 2e-3), (1e4, 0.005, 0.025, 1e-3)):
        s = g ** -0.5
        dt = dtfac / g
        tmax = 30 * np.log(g) / g
        r0, logm0, _, _ = build(g, fine, coarse)
        i1 = int(np.argmin(abs(r0 - 1.0)))
        t0 = 1 / (2 * g)
        rec_t = [t0] + list(np.geomspace(0.05 / g, 20 / g, 60))
        r, logm, rec, T1, F1 = run(g, fine, coarse, tmax, dt, rec_t, i1 - 1)
        # (a)
        tt, f = rec[t0]
        xin = r[1:]
        sel = (xin - r1) < 12 * s
        fa = f[sel]
        print(f"gamma={g:7.0f} fine={fine} N={len(r)} dt={dt:.1e}: sup_x f_x(1/2g) = {fa.max() / g:.4f} g at x-r1 = "
              f"{(xin[sel][fa.argmax()] - r1) / s:.2f} g^-1/2   (claim <= 0.9 g; analytic sup of RHS(4.1): {0.8788 * np.exp(1 / (2 * g)):.4f} g)")
        # pointwise (4.1) on resolved points
        worst = (0.0, None)
        for tk in rec_t[1:]:
            tt, f = rec[tk]
            d = xin - r1
            ok = (d >= 20 * fine * s) & (tt >= 0.05 * d * d) & (tt >= 50 * dt) & (f > 1e-6 * g)
            if ok.any():
                R = rhs41(xin[ok], tt, g, logm[1:][ok], logm[0])
                q = f[ok] / R
                k = int(np.argmax(q))
                if q[k] > worst[0]:
                    worst = (q[k], (d[ok][k] / s, tt * g))
        print(f"      max f_x(t)/RHS(4.1) over resolved (x,t) = {worst[0]:.4f} at (x-r1)/g^-1/2, g t = "
              f"({worst[1][0]:.2f}, {worst[1][1]:.3f})  (must be <= 1)")
        # (c) and E
        mass = np.trapezoid(F1, T1)
        mean = np.trapezoid(T1 * F1, T1)
        print(f"      from x=1: sup_t f_1 = {F1.max() / g:.4f} g at t = {T1[F1.argmax()] * g:.2f}/g (claim <= 0.9 g); "
              f"mass to t={tmax:.3g}: {mass:.5f}; E_1 sigma ~ {mean * g / np.log(g):.4f} log(g)/g (claim <= 1.5)")
