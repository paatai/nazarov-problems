"""Two clusters with the semicircle weight W_3 (Section 7 of the paper): the Gram-Schmidt orthonormalisation of
1, x, ..., x^{n-1}, e_D, e_D x, ..., e_D x^{n-1} in L^2(W_3).  Up to unimodular factors this is the Gram-Schmidt
orthonormalisation of U_0, ..., U_{n-1}, eU_0, ..., eU_{n-1}, where e = e^{i Lambda t}, Lambda = 3D/2, t = (2x-1)/3,
with Gram matrix [[I, X], [X^*, I]], X_kl = c_{k-l} - c_{k+l+2}, c_m = i^m J_m(Lambda) (Lemma 5.2(b)).
The Gram matrix is very ill-conditioned, so the computation (Cholesky factor, its inverse, and the values of the 2n
functions on a uniform grid of I) is done in ball arithmetic (python-flint acb, prec bits).  Reported: the maximum of
the moduli of all 2n functions over the grid (a lower bound for the supremum on I), the function and the grid point
where it is attained, and the largest ball radius of the computed values.  The grid has 4801 points, about 20 points
per period 2 pi/D of the beat e^{iDx} for D <= 6n, n <= 256.  Evidence only.  Writes two_cluster_semicircle_output.txt.
Jobs run in parallel worker processes, each single-threaded; the output order is fixed."""
import os, sys, time
from multiprocessing import Pool

PREC = 1500
NGRID = 4801
JOBS = [(n, q) for n in (32, 64, 128, 256) for q in (3.0, 4.0, 6.0)]

def gs_grid_max(args):
    n, q = args
    import flint
    from flint import acb, arb, acb_mat
    flint.ctx.prec = PREC
    t0 = time.time()
    Lam = arb(3) * arb(q) * n / 2
    J = [Lam.bessel_j(m) for m in range(0, 2 * n + 2)]
    ip = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
    c = [ip[m % 4] * J[m] for m in range(0, 2 * n + 2)]           # c_{-m} = c_m
    N = 2 * n
    G = [[acb(0)] * N for _ in range(N)]
    for a in range(N):
        G[a][a] = acb(1)
    for k in range(n):
        for l in range(n):
            x = c[abs(k - l)] - c[k + l + 2]
            G[k][n + l] = x
            G[n + l][k] = x.conjugate()
    Lc = [[acb(0)] * N for _ in range(N)]                          # G = Lc Lc^*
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
    A = acb_mat([[Linv[m, j].conjugate() for j in range(N)] for m in range(N)])   # u_m = sum_j A[m, j] f_j
    best = (-1.0, -1, -1); rad = 0.0
    chunk = 400
    for i0 in range(0, NGRID, chunk):
        idx = list(range(i0, min(i0 + chunk, NGRID)))
        F = [[None] * len(idx) for _ in range(N)]
        for jj, i in enumerate(idx):
            t = arb(-1) / 3 + 2 * arb(i) / (3 * (NGRID - 1))
            phi = t.acos(); sphi = phi.sin()
            ex = acb(0, Lam * t).exp()
            for k in range(n):
                u = ((k + 1) * phi).sin() / sphi
                F[k][jj] = acb(u); F[n + k][jj] = ex * u
        V = A * acb_mat(F)
        for m in range(N):
            for jj, i in enumerate(idx):
                v = abs(V[m, jj])
                f = float(v.mid())
                rad = max(rad, float(v.rad()))
                if f > best[0]:
                    best = (f, m, i)
    return n, q, best, rad, time.time() - t0

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    T0 = time.time()
    with Pool(nproc) as pool:
        res = pool.map(gs_grid_max, JOBS, chunksize=1)
    with open(os.path.join(here, "two_cluster_semicircle_output.txt"), "w") as out:
        def say(s=""):
            print(s, flush=True); out.write(s + "\n")
        say(f"Two clusters, weight W_3, Gram-Schmidt in the order 1, ..., x^(n-1), e_D, ..., e_D x^(n-1); {PREC} bits; "
            f"maximum over {NGRID} equally spaced points of I")
        for n, q, (f, m, i), rad, dt in res:
            say(f"n = {n:4d}  D/n = {q:4.2f}:  max = {f:.4f}  (function {m:4d}, x = {i / (NGRID - 1):.5f})  "
                f"largest ball radius {rad:.1e}  {dt:7.1f} s")
        say(f"wall time {time.time() - T0:.1f} s with {nproc} worker processes")
