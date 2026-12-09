"""Evidence for Lemma 5 / R2: K(t,r0) = E_{r0}[(t-tau)^{-1/2}; tau<t], tau = hitting time of r1,
the crude hitting density bound (Lemma 2), and the plateau value (1/2pi) e^{H(0)} q_t(r0, r) for ring data.

Implicit Euler for u_s = L u on a reversible chain (scale-function conductances), killed at r1 for tau.
By symmetry of q w.r.t. m, g_s := e^{H(0)} q_s(r, .) also solves g_s = L g (forward = backward)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from radial import R1, h_of_r, drift, _log_int


def grid(gamma, r_lo, r_hi, killed):
    g12 = gamma ** -0.5
    d_rim = 0.05 * g12
    e = [R1] if killed else [r_lo]
    r = e[0]
    while r < r_hi:
        d = d_rim + 0.02 * abs(r - R1)
        if r < R1:
            d = min(d, 2e-3, max(0.02 * r, 1e-5))
        else:
            d = min(d, 0.5 / abs(drift(np.array([r]), gamma)[0]), 0.05)
        r += d
        e.append(r)
    return np.array(e)


def generator(gamma, e, killed):
    c = 0.5 * (e[1:] + e[:-1])
    logw = lambda x: np.log(x) - h_of_r(x, gamma)
    loginvw = lambda x: -np.log(x) + h_of_r(x, gamma)
    logm = _log_int(e[:-1], e[1:], logw)
    logk = -_log_int(c[:-1], c[1:], loginvw)
    n = len(c)
    up = np.zeros(n); lo = np.zeros(n)
    up[:-1] = np.exp(logk - logm[:-1])
    lo[1:] = np.exp(logk - logm[1:])
    dg = -(up + lo)
    if killed:  # Dirichlet at r1 = e[0]: conductance from c0 to the boundary point
        lkb = -_log_int(np.array([e[0]]), np.array([c[0]]), loginvw)[0]
        dg[0] -= np.exp(lkb - logm[0])
    L = sp.diags([lo[1:], dg, up[:-1]], [-1, 0, 1], format="csc")
    return c, logm, L


def time_grid(gamma, dt_main, s_max):
    s1 = np.linspace(0, 3 / gamma, 301)
    s2_end = 1.0 - dt_main * np.floor((1.0 - 30 / gamma) / dt_main)
    s2 = np.linspace(3 / gamma, s2_end, 271)[1:]
    s3 = s2_end + dt_main * np.arange(1, int(round((s_max - s2_end) / dt_main)) + 1)
    return np.concatenate([s1, s2, s3])


def run(gamma, dt_main, t_list, s_max=2.2):
    nu = gamma / 2 - 4
    r0max = np.sqrt(1 + nu * s_max) * 1.25
    r_hi = r0max * 1.45
    # ---- killed chain: hitting time of r1 ----
    e = grid(gamma, None, r_hi, killed=True)
    c, logm, L = generator(gamma, e, True)
    n = len(c)
    sel = c <= r0max
    s = time_grid(gamma, dt_main, s_max)
    I = sp.identity(n, format="csc")
    facs = {}
    u = np.ones(n)
    K = {t: np.zeros(n) for t in t_list}
    dmax_early = 0.0      # max_x f_x(s) over s >= 0.55/gamma
    dmax_late = 0.0       # max_x f_x(s) over s >= 1/2
    for k in range(len(s) - 1):
        ds = s[k + 1] - s[k]
        key = round(ds / s[-1] * 1e12)
        if key not in facs:
            facs[key] = splu((I - ds * L).tocsc())
        un = facs[key].solve(u)
        f = (u - un) / ds
        if s[k] >= 0.55 / gamma:
            dmax_early = max(dmax_early, f[sel].max())
        if s[k] >= 0.5:
            dmax_late = max(dmax_late, f[sel].max())
        for t in t_list:
            if s[k + 1] <= t + 1e-12:
                K[t] += 2 * (np.sqrt(t - s[k]) - np.sqrt(max(t - s[k + 1], 0.0))) * f
        u = un
    print(f"gamma={gamma:g}  N_killed={n}  steps={len(s)-1}  r0max={r0max:.2f}")
    print(f"  crude density: max_x sup_(s>=0.55/g) f_x(s) / gamma = {dmax_early/gamma:.4f}   (Lemma 2 bound 0.869)")
    print(f"  late density : max_x sup_(s>=1/2)   f_x(s) / sqrt(g) = {dmax_late/np.sqrt(gamma):.4f}")
    for t in t_list:
        Kt = K[t][sel]
        j = int(np.argmax(Kt))
        print(f"  t={t:4.2f}: max_r0 K = {Kt[j]:.4f} at r0={c[sel][j]:.3f} (ring radius sqrt(1+nu t)={np.sqrt(1+nu*t):.3f});"
              f"  K/g^(1/4) = {Kt[j]/gamma**0.25:.4f}   [claimed bound 25 g^(1/4) = {25*gamma**0.25:.1f}]")
    # ---- full chain: plateau values for ring data ----
    e = grid(gamma, 2e-3, r_hi, killed=False)
    c, logm, L = generator(gamma, e, False)
    n = len(c)
    sel = c <= r0max
    I = sp.identity(n, format="csc")
    starts = [R1, R1 - 0.01, R1 - 0.05, R1 / 2]
    for rs in starts:
        i0 = int(np.argmin(abs(c - rs)))
        g = np.zeros(n); g[i0] = np.exp(-logm[i0])
        facs = {}
        best = (0.0, 0.0, 0.0)
        for k in range(len(s) - 1):
            ds = s[k + 1] - s[k]
            key = round(ds / s[-1] * 1e12)
            if key not in facs:
                facs[key] = splu((I - ds * L).tocsc())
            g = facs[key].solve(g)
            if s[k + 1] >= 1.0 - 1e-12:
                j = int(np.argmax(g[sel]))
                val = g[sel][j] / (2 * np.pi)
                if val > best[0]:
                    best = (val, s[k + 1], c[sel][j])
        print(f"  plateau r={c[i0]:.4f}: sup over ring radii r0 and t in [1,{s_max}] of P_t rho_0(r) = {best[0]:.4f}"
              f" (t={best[1]:.4f}, r0={best[2]:.3f});  /g^(1/4) = {best[0]/gamma**0.25:.4f}")
    sys.stdout.flush()


if __name__ == "__main__":
    run(100.0, 2e-4, [1.0, 1.5, 2.0])
    run(1000.0, 1e-4, [1.0, 1.5, 2.0])
