"""Constructor D: is the one-variable moment relaxation (Q') enough for prob:L1 at p = 4?

(Q') measures alpha_t (antipodal part) and beta_t (diagonal part) on u = a^2 >= 0 (already multiplied by u):
  constraint for every polynomial Q of degree <= j:   int Q^2 d alpha_t <= theta_j int Q^2 d beta_t,
  theta_j = m eps / (1 - m eps), m = 2j+1  (odd P(a) = a Q(a^2) of degree m; Dirichlet-form bound for P(g), deg <= m k).
  Second-order variant: theta_j = (m eps)^2 (from ||Delta P(g)||_2 <= m k ||P(g)||_2, exact antipodality).
target failure:  int u d alpha_t  >=  C int u d beta_t  with C large.
Candidate: alpha_t = delta_1; beta_t = Bs delta_{u0} + Bt * rho, rho density ~ u^{-gamma} on [1, U] (normalised).
For each j we compute K_j(1,1) = max_Q Q(1)^2 / int Q^2 d beta_t (reproducing kernel) in mpmath and compare with theta_j.
Usage: python3 moment_relax.py eps gamma U Bs Bt u0 [order]
"""
import sys
import mpmath as mp

mp.mp.dps = 120


def legendre_nodes(N):
    # nodes/weights on [-1,1] via mpmath polynomial roots (Golub-Welsch would be nicer; N moderate)
    xs = []
    ws = []
    for i in range(1, N + 1):
        x = mp.cos(mp.pi * (i - mp.mpf(1) / 4) / (N + mp.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mp.mpf(1), x
            for kk in range(2, N + 1):
                p0, p1 = p1, ((2 * kk - 1) * x * p1 - (kk - 1) * p0) / kk
            dp = N * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mp.mpf(10) ** (-mp.mp.dps + 10):
                break
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


def build_measure(gamma, U, Bs, Bt, u0, N=160):
    xs, ws = legendre_nodes(N)
    L = mp.log(U)
    pts, wts = [], []
    tot = mp.mpf(0)
    for x, w in zip(xs, ws):
        s = (x + 1) * L / 2
        u = mp.e ** s
        dens = mp.e ** ((1 - gamma) * s)  # u^{-gamma} du = u^{1-gamma} ds
        pts.append(u)
        wts.append(w * L / 2 * dens)
        tot += w * L / 2 * dens
    wts = [Bt * w / tot for w in wts]
    pts.append(mp.mpf(u0)); wts.append(mp.mpf(Bs))
    return pts, wts


def kernel_at_1(pts, wts, j, scale):
    # basis: Chebyshev T_l(2u/scale - 1) on [0, scale]
    def basis(u):
        t = 2 * u / scale - 1
        b = [mp.mpf(1), t]
        for l in range(2, j + 1):
            b.append(2 * t * b[-1] - b[-2])
        return b[: j + 1]
    G = mp.matrix(j + 1, j + 1)
    for u, w in zip(pts, wts):
        b = basis(u)
        for r in range(j + 1):
            br = b[r] * w
            for s in range(j + 1):
                G[r, s] += br * b[s]
    v = mp.matrix(basis(mp.mpf(1)))
    x = mp.lu_solve(G, v)
    return (v.T * x)[0]


if __name__ == "__main__":
    eps = mp.mpf(sys.argv[1]); gamma = mp.mpf(sys.argv[2]); U = mp.mpf(sys.argv[3])
    Bs = mp.mpf(sys.argv[4]); Bt = mp.mpf(sys.argv[5]); u0 = mp.mpf(sys.argv[6])
    order = sys.argv[7] if len(sys.argv) > 7 else "first"
    pts, wts = build_measure(gamma, U, Bs, Bt, u0)
    mean_beta = sum(u * w for u, w in zip(pts, wts))
    print(f"eps={eps} gamma={gamma} U={U} Bs={Bs} Bt={Bt} u0={u0} order={order}")
    print(f"int u d alpha / int u d beta = {mp.nstr(1/mean_beta, 6)}   (target fails by this factor)")
    jmax = int((1 / eps - 1) / 2)
    worst = mp.mpf(0)
    for j in range(0, jmax + 1):
        m = 2 * j + 1
        th = m * eps / (1 - m * eps) if order == "first" else (m * eps) ** 2
        if th <= 0:
            continue
        K = kernel_at_1(pts, wts, j, U)
        r = K / th
        worst = max(worst, r)
        if j < 12 or j % 5 == 0 or j == jmax:
            print(f"j={j:3d} m={m:3d} theta={mp.nstr(th,5):>10} K(1,1)={mp.nstr(K,6):>12} K/theta={mp.nstr(r,6)}")
    print(f"max_j K/theta = {mp.nstr(worst,6)}  (constraints hold iff <= 1)")
