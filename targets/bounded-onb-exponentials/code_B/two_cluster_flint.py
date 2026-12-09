"""Gram-Schmidt basis for two clusters H = P_{n-1} + e_D P_{n-1} with the semicircle weight W_L (as in
two_cluster_gs.py), computed with python-flint ball arithmetic (prec bits) for larger n.
Order: U_0..U_{n-1}, then e U_0..e U_{n-1} (e = e^{i Lam t}, Lam = D L/2).  Reports sup over a grid of I of the GS
basis (all functions and the second block separately), the index l of the worst second-block function, and the
barrier lambda.  Usage: python3 two_cluster_flint.py L prec n1,n2 r1,r2,... [tag].  Evidence only."""
import os, sys, time
import flint
from flint import acb, arb, acb_mat

def gs_sup(n, D, L, prec, ngrid=241):
    fl, rad = gs_values(n, D, L, prec, ngrid)
    N = 2 * n
    sup_all = 0.0; sup2 = 0.0; worst_l = -1; lam = 0.0
    for i in range(ngrid):
        col = [fl[m][i] for m in range(N)]
        sup_all = max(sup_all, max(col))
        mx2 = max(col[n:])
        if mx2 > sup2:
            sup2 = mx2; worst_l = col[n:].index(mx2)
        lam = max(lam, sum(x * x for x in col) / N)
    return sup_all, sup2, worst_l, lam ** 0.5, rad

def gs_values(n, D, L, prec, ngrid=241):
    """|u_m(x_i)| (floats) on the uniform grid x_i of I, and a sample ball radius."""
    flint.ctx.prec = prec
    L = arb(L); D = arb(D); Lam = D * L / 2
    J = [Lam.bessel_j(nu) for nu in range(0, 2 * n + 2)]
    ip = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
    X = [[None] * n for _ in range(n)]
    for k in range(n):
        for l in range(k, n):
            s = acb(0)
            for j in range(min(k, l) + 1):
                m = abs(k - l) + 2 * j
                s += ip[m % 4] * (m + 1) * J[m + 1]
            X[k][l] = X[l][k] = 2 * s / Lam
    N = 2 * n
    G = [[acb(0)] * N for _ in range(N)]
    for a in range(N):
        G[a][a] = acb(1)
    for k in range(n):
        for l in range(n):
            G[k][n + l] = X[k][l]
            G[n + l][k] = X[k][l].conjugate()
    # Cholesky G = Lc Lc^*
    Lc = [[acb(0)] * N for _ in range(N)]
    for j in range(N):
        s = G[j][j]
        for p in range(j):
            s -= Lc[j][p] * Lc[j][p].conjugate()
        d = s.real.sqrt()
        Lc[j][j] = acb(d)
        for i in range(j + 1, N):
            s = G[i][j]
            for p in range(j):
                s -= Lc[i][p] * Lc[j][p].conjugate()
            Lc[i][j] = s / d
    Linv = acb_mat(Lc).inv()
    A = acb_mat([[Linv[m, j].conjugate() for j in range(N)] for m in range(N)])   # u_m = sum_j A[m,j] f_j
    F = [[None] * ngrid for _ in range(N)]
    for i in range(ngrid):
        t = -1 / L + 2 * arb(i) / ((ngrid - 1) * L)
        phi = t.acos(); sphi = phi.sin()
        ex = acb(0, Lam * t).exp()
        for k in range(n):
            u = ((k + 1) * phi).sin() / sphi
            F[k][i] = acb(u); F[n + k][i] = ex * u
    V = A * acb_mat(F)
    fl = [[float(abs(V[m, i]).mid()) for i in range(ngrid)] for m in range(N)]
    rad = max(float(abs(V[m, i]).rad()) for m in range(N) for i in range(0, ngrid, 40))
    return fl, rad

if __name__ == "__main__":
    L = float(sys.argv[1]); prec = int(sys.argv[2])
    ns = [int(s) for s in sys.argv[3].split(",")]
    rs = [float(s) for s in sys.argv[4].split(",")]
    tag = sys.argv[5] if len(sys.argv) > 5 else ""
    out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"two_cluster_flint_L{L:g}{tag}.txt"), "a")
    def say(s=""):
        print(s, flush=True); out.write(s + "\n"); out.flush()
    say(f"# L = {L}, prec = {prec} bits; n, D/n, sup GS (all), sup GS (block 2), worst l, lambda, ball radius, time")
    for n in ns:
        for r in rs:
            t0 = time.time()
            a, b, wl, lam, rad = gs_sup(n, r * n, L, prec)
            say(f"n={n:4d} D/n={r:5.2f}  GS={a:7.4f}  block2={b:7.4f}  worst l={wl:4d}  lam={lam:6.4f}  rad={rad:.1e}  "
                f"{time.time() - t0:6.1f}s")
    out.close()
