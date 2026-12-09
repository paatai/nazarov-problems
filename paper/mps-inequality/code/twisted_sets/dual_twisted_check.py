"""Numerical check of the twisted dual function (Proposition P of blind_reconstruction_C.md).

T = sum_j f_j g_j phi_j with twisted pieces f_j = sum_{gamma in Gamma_j} u_gamma/R(gamma) e_{-gamma},
g_j = exp(-eta (sum_{r>j} |f_r|)^natural), phi_j(t) = v_{delta_j}(e(t)), delta_j = eps^2 2^-j.
Computed on a uniform midpoint grid of M points of I, with the analytic completion by FFT and the
pairings int_I e_x F by the midpoint rule.  We report, against the proved bounds:
  * ||T||_inf                                 (bound E_eta)
  * max R(gamma)|int e_gamma T - u_gamma/R(gamma)|   (bound rho0 = 4A beta + kappa S(eps))
  * the lower-block twist leakage R(gamma)|sum_{j<J} int e_gamma f_j g_j phi_j|  and the same without
    cutoffs (eps = 0), to show the role of the cutoffs
  * sum over frequencies above / below the segment of |int e_mu T|   (bounds L_up(eps), L_down)
  * the contour identity of Lemma 6.3 on one example.
Numerics are evidence only; nothing in the proof depends on them.
"""
import math
import os
import sys

import numpy as np

KM = 2 + math.sqrt(2)
rng = np.random.default_rng(20261209)


def grid(M):
    return -0.5 + (np.arange(M) + 0.5) / M


def natural(psi):
    M = psi.size
    X = np.fft.fft(psi)
    c = np.zeros(M)
    c[0] = 1.0
    c[1:M // 2] = 2.0
    return np.fft.ifft(X * c)


def pair_direct(x_list, F, t, chunk=4):
    """int_I e_x F dt for each x in x_list (midpoint rule, direct)."""
    M = t.size
    out = np.empty(len(x_list), complex)
    xs = np.asarray(x_list, float)
    for i in range(0, xs.size, chunk):
        E = np.exp(2j * np.pi * np.outer(xs[i:i + chunk], t))
        out[i:i + chunk] = E @ F / M
    return out


def pair(x_list, F, t, pad=4, npts=24):
    """Same midpoint-rule sum, evaluated on x in (1/pad)Z by one zero-padded FFT and then
    interpolated (Lagrange, npts nodes); x -> sum_m F_m e(x t_m)/M is an exponential sum of type pi."""
    M = t.size
    xs = np.asarray(x_list, float)
    L = pad * M
    buf = np.zeros(L, complex)
    buf[:M] = F
    S = np.fft.ifft(buf) * L / M          # S[k] = (1/M) sum_m F_m e(k m / L)
    k0 = np.floor(pad * xs).astype(np.int64) - npts // 2 + 1
    ks = k0[:, None] + np.arange(npts)[None, :]
    xk = ks / pad
    vals = S[np.mod(ks, L)] * np.exp(2j * np.pi * xk * t[0])
    q = np.arange(npts)
    w = (-1.0) ** q * np.array([math.comb(npts - 1, int(i)) for i in q], float)   # equispaced barycentric weights
    diff = xs[:, None] - xk
    exact = np.abs(diff) < 1e-13
    diff[exact] = 1.0
    lw = w[None, :] / diff
    out = np.sum(lw * vals, axis=1) / np.sum(lw, axis=1)
    rows = np.where(exact.any(axis=1))[0]
    for i in rows:
        out[i] = vals[i, np.where(exact[i])[0][0]]
    return out


def build(gam, ranks, u, eta, eps, t, keep_pieces=False):
    jj = np.floor(np.log2(ranks)).astype(int)
    blocks = sorted(set(jj))
    f = {}
    for j in blocks:
        idx = np.where(jj == j)[0]
        acc = np.zeros(t.size, complex)
        for i0 in range(0, idx.size, 8):
            ii = idx[i0:i0 + 8]
            acc += np.exp(-2j * np.pi * np.outer(t, gam[ii])) @ (u[ii] / ranks[ii])
        f[j] = acc
    absf = {j: np.abs(f[j]) for j in blocks}
    z = np.exp(2j * np.pi * t)
    T = np.zeros(t.size, complex)
    pieces = {}
    tail = np.zeros(t.size)
    for j in reversed(blocks):
        g = np.exp(-natural(eta * tail))
        if eps > 0:
            d = eps ** 2 * 2.0 ** (-j)
            phi = (1 + z) / (1 + z + d)
        else:
            phi = 1.0
        V = g * phi
        P = f[j] * V
        T += P
        if keep_pieces:
            pieces[j] = (P, V)
        tail = tail + absf[j]
    return T, pieces, jj


def S_analytic(eps):
    L = math.log(1 + eps ** -2)
    return 2 + 3 * math.log(2) + math.pi ** 2 / 12 + (1 + eps ** 2) * (1 + L) + L ** 2 / 2


def bounds(kappa, eta, eps):
    A = 2 ** (math.pi * kappa / 2)
    beta = A * KM * eta + eps / math.sqrt(2)
    E = 1 / (1 - math.exp(-eta))
    rho0 = 4 * A * beta + kappa * S_analytic(eps)
    Lup = (eps ** -2 + 2 * math.log(1 / eps) + 2.47) / math.pi
    Ldown = 0.8420 + 2 * KM * beta
    return dict(E=E, rho0=rho0, Lup=Lup, Ldown=Ldown, A=A, beta=beta)


def twisted_segment(m, ell, kappa, kind, gaps="unit"):
    """gamma_i = n_i + tau_i, ranks ell+1..ell+m, |tau_k - tau_i| <= kappa log((ell+k)/(ell+i))."""
    R = ell + np.arange(1, m + 1, dtype=float)
    if gaps == "unit":
        n = np.arange(m, dtype=float)
    else:
        n = np.concatenate([[0.0], np.cumsum(rng.integers(1, 4, size=m - 1))]).astype(float)
    if kind == "log":
        tau = kappa * np.log(R)
    elif kind == "zigzag":
        # twist alternating in direction on each dyadic block, extremal increments
        tau = np.zeros(m)
        for i in range(1, m):
            sgn = 1.0 if int(math.floor(math.log2(R[i]))) % 2 == 0 else -1.0
            tau[i] = tau[i - 1] + sgn * kappa * math.log(R[i] / R[i - 1])
    else:
        raise ValueError(kind)
    return n + tau, R


def check_hypothesis(gam, R, kappa):
    d = gam[None, :] - gam[:, None]
    fr = np.abs(d - np.round(d))
    lr = np.abs(np.log(R[None, :] / R[:, None]))
    return bool(np.all(fr <= kappa * lr + 1e-12))


def main(M_exp=20):
    here = os.path.dirname(os.path.abspath(__file__))
    out = open(os.path.join(here, "dual_twisted_check.txt"), "w")

    def pr(s=""):
        print(s, flush=True)
        out.write(s + "\n")

    M = 2 ** M_exp
    t = grid(M)
    pr(f"grid: M = 2^{M_exp} midpoints of I")
    Ftest = np.exp(-2j * np.pi * 3.3 * t) * (1 + 0.5 * np.cos(2 * np.pi * t)) + np.sign(t)
    xt = np.array([0.37, 5.5, 17.123, 250.77, 1999.5, -12.25])
    dev = np.max(np.abs(pair(xt, Ftest, t) - pair_direct(xt, Ftest, t)))
    pr(f"FFT+interpolation pairing vs direct midpoint sum: max deviation {dev:.2e}")
    pr("")

    # ---------- Part 1: whole set slowly twisted (R1 setting), diagonal errors and lower twist leakage
    pr("Part 1 (R1 setting, Gamma = Lambda, ell = 0, m = 256)")
    pr(f"{'kappa':>6} {'kind':>7} {'phases':>6} {'eta':>6} {'eps':>6} | {'||T||':>6} {'E_eta':>6} | "
       f"{'diag err':>8} {'rho0':>6} | {'twist leak':>10} {'(eps=0)':>8} {'bound k*S':>9}")
    for kappa, kind in [(0.001, "log"), (0.01, "log"), (0.05, "log"), (0.05, "zigzag"), (0.1, "log")]:
        gam, R = twisted_segment(256, 0, kappa, kind)
        assert check_hypothesis(gam, R, kappa)
        for ph in ["random", "alt", "one"]:
            if ph == "random":
                u = np.exp(2j * np.pi * rng.random(gam.size))
            elif ph == "alt":
                u = (-1.0) ** np.arange(gam.size) + 0j
            else:
                u = np.ones(gam.size, complex)
            for eta, eps in [(0.0163, 0.1194), (0.03, 0.25)]:
                T, pcs, jj = build(gam, R, u, eta, eps, t, keep_pieces=True)
                b = bounds(kappa, eta, eps)
                diag = pair(gam, T, t)
                derr = np.max(R * np.abs(diag - u / R))
                # lower twist leakage for all targets (sum over lower blocks)
                low = np.zeros(gam.size, complex)
                for j, (P, V) in pcs.items():
                    sel = np.where(jj > j)[0]
                    if sel.size:
                        low[sel] += pair(gam[sel], P, t)
                lowerr = np.max(R * np.abs(low))
                T0, pcs0, _ = build(gam, R, u, eta, 0.0, t, keep_pieces=True)
                low0 = np.zeros(gam.size, complex)
                for j, (P, V) in pcs0.items():
                    sel = np.where(jj > j)[0]
                    if sel.size:
                        low0[sel] += pair(gam[sel], P, t)
                lowerr0 = np.max(R * np.abs(low0))
                pr(f"{kappa:6.3f} {kind:>7} {ph:>6} {eta:6.4f} {eps:6.4f} | {np.max(np.abs(T)):6.3f} {b['E']:6.2f} | "
                   f"{derr:8.4f} {b['rho0']:6.3f} | {lowerr:10.5f} {lowerr0:8.5f} {kappa * S_analytic(eps):9.4f}")
    pr("")

    # ---------- Part 2: growth of the lower twist leakage with N, with and without cutoffs
    pr("Part 2 (growth in m of the lower-block twist leakage, kappa = 0.05, log twist, phases one)")
    pr(f"{'m':>6} | {'eps=0.25':>9} {'eps=0':>9}   (max_gamma R(gamma)|sum_(j<J) int e_gamma f_j g_j phi_j|)")
    for m in [32, 64, 128, 256, 512, 1024]:
        gam, R = twisted_segment(m, 0, 0.05, "log")
        u = np.ones(m, complex)
        res = []
        for eps in [0.25, 0.0]:
            T, pcs, jj = build(gam, R, u, 0.03, eps, t, keep_pieces=True)
            low = np.zeros(m, complex)
            for j, (P, V) in pcs.items():
                sel = np.where(jj > j)[0]
                if sel.size:
                    low[sel] += pair(gam[sel], P, t)
            res.append(np.max(R * np.abs(low)))
        pr(f"{m:6d} | {res[0]:9.5f} {res[1]:9.5f}")
    pr("")

    # ---------- Part 3: R2 setting, segment with frequencies below and above
    pr("Part 3 (R2 setting: twisted segment Gamma with ell frequencies below and many above)")
    pr(f"{'kappa':>6} {'ell':>5} {'m':>5} {'#above':>6} {'phases':>6} | {'diag err':>8} {'rho0':>6} | "
       f"{'up leak':>8} {'L_up':>6} | {'down leak':>9} {'L_down':>6}")
    eta, eps = 0.0163, 0.1194
    for kappa, ell, m, nabove in [(0.001, 100, 200, 2048), (0.05, 100, 200, 2048), (0.05, 400, 300, 2048),
                                  (0.1, 60, 256, 4096)]:
        gam, R = twisted_segment(m, ell, kappa, "log")
        assert check_hypothesis(gam, R, kappa)
        below = gam[0] - 1 - np.concatenate([[0.0], np.cumsum(1 + 0.5 * rng.random(ell - 1))])[::-1] - 0.37
        above = gam[-1] + 1 + np.concatenate([[0.0], np.cumsum(1 + 0.2 * rng.random(nabove - 1))]) + 0.5
        for ph in ["random", "alt"]:
            u = np.exp(2j * np.pi * rng.random(m)) if ph == "random" else (-1.0) ** np.arange(m) + 0j
            T, _, _ = build(gam, R, u, eta, eps, t)
            b = bounds(kappa, eta, eps)
            derr = np.max(R * np.abs(pair(gam, T, t) - u / R))
            up = np.sum(np.abs(pair(above, T, t)))
            down = np.sum(np.abs(pair(below, T, t)))
            pr(f"{kappa:6.3f} {ell:5d} {m:5d} {nabove:6d} {ph:>6} | {derr:8.4f} {b['rho0']:6.3f} | "
               f"{up:8.4f} {b['Lup']:6.2f} | {down:9.4f} {b['Ldown']:6.3f}")
    pr("")

    # ---------- Part 4: contour identity (Lemma 6.3) for V = g_j phi_j and non-integer s
    pr("Part 4 (contour identity int_I e_s V = sin(pi s)/pi * int_0^1 r^(s-1) V(-r) dr, V = g_j phi_j)")
    gam, R = twisted_segment(128, 0, 0.05, "log")
    u = np.exp(2j * np.pi * rng.random(128))
    T, pcs, jj = build(gam, R, u, 0.03, 0.25, t, keep_pieces=True)
    jsel = 3
    P, V = pcs[jsel]
    dlt = 0.25 ** 2 * 2.0 ** (-jsel)
    Vh = np.fft.fft(V) / M * np.exp(-2j * np.pi * np.arange(M) * t[0])   # hat V(k), k = 0..M-1 (aliased)
    vk = Vh[:M // 2]
    kk = np.arange(M // 2)
    # Gauss-Legendre nodes on [1e-12, 1-1e-6], graded geometrically toward r = 0 and r = 1
    gx, gw = np.polynomial.legendre.leggauss(16)
    edges = np.concatenate([np.geomspace(1e-12, 0.5, 60)[:-1], 1 - np.geomspace(0.5, 1e-6, 40)])
    rr, ww = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        rr.append(0.5 * (a + b) + 0.5 * (b - a) * gx)
        ww.append(0.5 * (b - a) * gw)
    rr, ww = np.concatenate(rr), np.concatenate(ww)
    Vneg = np.array([np.sum(vk * np.exp(kk * np.log(r)) * (-1.0) ** kk) for r in rr])
    ratio = np.max(np.abs(Vneg) / ((1 - rr) / (1 - rr + dlt)))
    for s in [0.3, 1.7, 5.25, 40.9]:
        lhs = pair([s], V, t)[0]
        rhs = math.sin(math.pi * s) / math.pi * (np.sum(ww * rr ** (s - 1) * Vneg) + vk[0] * 1e-12 ** s / s)
        pr(f"   s = {s:6.2f}: lhs = {lhs.real:+.6f}{lhs.imag:+.6f}i   rhs = {rhs.real:+.6f}{rhs.imag:+.6f}i")
    neg = np.sum(np.abs(Vh[M // 2:]) ** 2) / np.sum(np.abs(Vh) ** 2)
    pr(f"   relative L^2 mass of negative frequencies of the computed V (should be ~0): {neg:.2e}")
    pr(f"   max_r |V(-r)| / ((1-r)/(1-r+delta_j)) on the quadrature nodes (should be <= 1): {ratio:.4f}")
    out.close()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 20)
