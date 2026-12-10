"""Evidence-only numerics for blind reconstruction E (chemotaxis-bound, N178).

(R3) J(alpha) = int_0^V E_a[ theta(alpha + A_v) 1_S(R_v) ] dv / int_S r dr,  S = [a - 4/gamma, a),
     computed exactly in the angular modes: E_a[e^{-l^2(alpha+A_v)} h(R_v)] = e^{-l^2 alpha} E_a[e^{-l^2 A_v} h(R_v)],
     where E_a[e^{-l^2 A_v} h(R_v)] is the radial semigroup with killing l^2/r^2 (Feynman-Kac).
     Radial generator f'' + b f' = m^{-1}(m f')', m(r) = r e^{H(r)}, discretised by an exponentially
     fitted finite-volume scheme (exact conductances 1/int dr/m), reflecting at r_max = 2c+1.
     Time integral over [0,V] done exactly in the eigenbasis of the symmetrised tridiagonal matrix.
(R4) P_c(tau_{2c} <= V) by backward Euler for u_t = L u on (0,2c), u(2c)=1, u(.,0)=0.

Usage: python3 r3_r4_check.py r3 GAMMA A     |  python3 r3_r4_check.py r4
"""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_banded

R1 = 2 ** -0.5
XG, WG = np.polynomial.legendre.leggauss(8)


def H(r, g):
    r = np.asarray(r, dtype=float)
    out = np.where(r < R1, g / 8 * (1 - np.log(2)), 0.0)
    mid = (r >= R1) & (r < 1)
    out = np.where(mid, g / 4 * (np.log(np.maximum(r, 1e-300)) + 1 - r ** 2), out)
    out = np.where(r >= 1, -g / 4 * np.log(np.maximum(r, 1e-300)), out)
    return out


def log_int(f_log, lo, hi):
    """log of int_lo^hi exp(f_log(x)) dx, vectorised over intervals."""
    x = 0.5 * (hi - lo)[:, None] * XG[None, :] + 0.5 * (hi + lo)[:, None]
    lv = f_log(x) + np.log(WG)[None, :] + np.log(0.5 * (hi - lo))[:, None]
    mx = lv.max(axis=1)
    return mx + np.log(np.exp(lv - mx[:, None]).sum(axis=1))


def grid(a, rmax, hf, hc, extra_fine=()):
    """cell edges: fine (hf) within 0.25 of a, coarse (hc) elsewhere; a is a cell centre."""
    pts = [0.0]
    r = 0.0
    lo, hi = a - 0.25, a + 0.25
    while r < rmax:
        h = hf if (lo <= r <= hi) else hc
        r = r + h
        pts.append(r)
    e = np.array(pts)
    # shift so that a is a cell centre
    i = np.searchsorted(e, a) - 1
    shift = a - 0.5 * (e[i] + e[i + 1])
    e[1:] = e[1:] + shift
    e = e[e > 0]
    e = np.concatenate([[0.0], e])
    return e


def fv(edges, g):
    lo, hi = edges[:-1], edges[1:]
    cen = 0.5 * (lo + hi)
    logm = log_int(lambda x: np.log(x) + H(x, g), lo, hi)
    # conductances between consecutive centres
    logc = -log_int(lambda x: -H(x, g) - np.log(x), cen[:-1], cen[1:])
    return cen, logm, logc


def r3(g, a, V=1.5, alphas=(1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1, 1.0)):
    c = max(a, 1.0)
    edges = grid(a, 2 * c + 1, 1e-3, 4e-3)
    cen, logm, logc = fv(edges, g)
    n = len(cen)
    ia = int(np.argmin(abs(cen - a)))
    delta = 4.0 / g
    S = np.where((cen > a - delta) & (cen < a - 1e-12))[0]
    normS = 0.5 * (edges[S[-1] + 1] ** 2 - edges[S[0]] ** 2)
    # symmetric tridiagonal (killing added per mode)
    cm_up = np.zeros(n)
    cm_dn = np.zeros(n)
    cm_up[:-1] = np.exp(logc - logm[:-1])
    cm_dn[1:] = np.exp(logc - logm[1:])
    d0 = -(cm_up + cm_dn)
    off = np.exp(logc - 0.5 * (logm[:-1] + logm[1:]))
    wS = np.exp(0.5 * (logm[S] - logm[ia]))
    amin = min(alphas)
    L = int(np.sqrt(25.0 / amin)) + 1
    I = np.zeros(L + 1)
    for l in range(L + 1):
        d = d0 - l * l / cen ** 2
        w, vec = eigh_tridiagonal(d, off)
        gw = np.where(w < -1e-14, (np.exp(w * V) - 1) / np.where(w < -1e-14, w, 1), V)
        I[l] = wS @ (vec[S, :] @ (vec[ia, :] * gw))
    out = []
    for al in alphas:
        wts = np.exp(-np.arange(L + 1) ** 2 * al)
        tot = I[0] + 2 * np.sum(wts[1:] * I[1:])
        J = tot / normS
        out.append((al, J, 1 + max(0.0, np.log(V / al))))
    return n, L, out


def r4(g, c, Vs=(1.0, 2.0), dt=1e-3):
    edges = grid(c, 2 * c, 2e-3, 2e-3)
    edges = edges[edges <= 2 * c + 1e-12]
    if edges[-1] < 2 * c - 1e-9:
        edges = np.append(edges, 2 * c)
    cen, logm, logc = fv(edges, g)
    # absorbing at r = 2c: add a ghost node at 2c with u = 1, conductance from last centre to 2c
    lo = cen[-1:]
    hi = np.array([2 * c])
    logc_b = -log_int(lambda x: -H(x, g) - np.log(x), lo, hi)[0]
    n = len(cen)
    up = np.zeros(n)
    dn = np.zeros(n)
    up[:-1] = np.exp(logc - logm[:-1])
    dn[1:] = np.exp(logc - logm[1:])
    ub = np.exp(logc_b - logm[-1])
    diag = up + dn
    diag[-1] += ub
    ab = np.zeros((3, n))
    ab[0, 1:] = -dt * up[:-1]
    ab[1, :] = 1 + dt * diag
    ab[2, :-1] = -dt * dn[1:]
    u = np.zeros(n)
    ic = int(np.argmin(abs(cen - c)))
    res = {}
    steps = int(round(max(Vs) / dt))
    for k in range(1, steps + 1):
        rhs = u.copy()
        rhs[-1] += dt * ub
        u = solve_banded((1, 1), ab, rhs)
        tv = k * dt
        for V in Vs:
            if abs(tv - V) < dt / 2:
                res[V] = (u[ic], u[cen <= c].max())
    return res


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "r3":
        g = float(sys.argv[2])
        a = float(sys.argv[3])
        n, L, out = r3(g, a)
        print(f"R3 gamma={g:g} a={a:g} shell=[a-4/gamma,a) V=1.5 cells={n} modes=0..{L}")
        for al, J, ref in out:
            print(f"  alpha={al:8.1e}  J={J:9.4f}  1+log+(V/alpha)={ref:7.3f}  ratio={J/ref:7.4f}")
    else:
        print("R4: P_c(tau_{2c} <= V); bound_proved = 0.15 (1+V) g^2 e^{-g/8}; stated = g^2 e^{-3g/32}")
        for g in (50.0, 100.0, 200.0, 400.0):
            for c in (1.0, 2.0):
                res = r4(g, c)
                for V, (pc, pmax) in sorted(res.items()):
                    bnd = 0.15 * (1 + V) * g ** 2 * np.exp(-g / 8)
                    print(f"  gamma={g:5.0f} c={c:3.1f} V={V:3.1f}  P_c={pc:10.3e}  max_(r<=c)={pmax:10.3e}"
                          f"  proved_bound={bnd:10.3e}  ratio={pmax/bnd:9.2e}  log(P)/gamma={np.log(pmax)/g:7.4f}")
