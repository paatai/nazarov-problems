"""Gram-Schmidt bases of H = P_{n-1} + e_D P_{n-1} (weight W_L, L = 3 by default) in different orders, python-flint
ball arithmetic.  Basis functions f_a: U_k (a = k) and e U_l (a = n + l), e = e^{i Lam t}, Lam = D L/2.
Orders: 'block'  = U_0..U_{n-1}, eU_0..eU_{n-1}          (constructor B's GS)
        'inter'  = U_0, eU_0, U_1, eU_1, ...              (degree flag of the 2x2 matrix polynomials)
        'rblock' = U_0..U_{n-1}, eU_{n-1}, ..., eU_0      (second block in reverse degree order)
Reports sup over a grid of I of all GS functions, the barrier lambda, and the ball radius.  Evidence only.
Usage: python3 gs_orders.py order L prec n1,n2 r1,r2,... [tag]"""
import os, sys, time
import flint
from flint import acb, arb, acb_mat

def gram_and_values(n, D, L, prec, ngrid):
    flint.ctx.prec = prec
    L = arb(L); D = arb(D); Lam = D * L / 2
    J = [Lam.bessel_j(nu) for nu in range(0, 2 * n + 3)]
    ip = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
    def c(m):
        a = abs(m)
        v = J[a] if (m >= 0 or a % 2 == 0) else -J[a]
        return ip[m % 4] * v
    X = [[c(k - l) - c(k + l + 2) for l in range(n)] for k in range(n)]   # <e U_l, U_k>
    N = 2 * n
    G = [[acb(0)] * N for _ in range(N)]                                     # G[a][b] = <f_b, f_a>
    for a in range(N):
        G[a][a] = acb(1)
    for k in range(n):
        for l in range(n):
            G[k][n + l] = X[k][l].conjugate()      # <f_{n+l}, f_k>^* ... see below
            G[n + l][k] = X[k][l]
    # convention: G[a][b] = <f_a, f_b> = int f_a conj(f_b) W.  <eU_l, U_k> = X[k][l], so G[n+l][k] = X[k][l].
    F = [[None] * ngrid for _ in range(N)]
    for i in range(ngrid):
        t = -1 / L + 2 * arb(i) / ((ngrid - 1) * L)
        phi = t.acos(); sphi = phi.sin()
        ex = acb(0, Lam * t).exp()
        for k in range(n):
            u = ((k + 1) * phi).sin() / sphi
            F[k][i] = acb(u); F[n + k][i] = ex * u
    return G, F

def gs_sup(order, n, D, L, prec, ngrid=241):
    G, F = gram_and_values(n, D, L, prec, ngrid)
    N = 2 * n
    if order == "block":
        perm = list(range(N))
    elif order == "inter":
        perm = [x for k in range(n) for x in (k, n + k)]
    elif order == "rblock":
        perm = list(range(n)) + [n + l for l in reversed(range(n))]
    else:
        raise ValueError(order)
    Gp = [[G[perm[a]][perm[b]] for b in range(N)] for a in range(N)]
    # Want u_m = sum_{j<=m} A[m][j] f_{perm j} orthonormal.  With M[a][b] = <f_a, f_b> (Hermitian), Cholesky of
    # M^T = conj(M): conj(M) = Lc Lc^*, then A = Lc^{-1} gives <u_m,u_p> = (A conj(M)... ) -- implement directly:
    # Gram matrix in the usual "column" convention: Gc[a][b] = <f_b, f_a> = conj(Gp[a][b]).
    Gc = [[Gp[a][b].conjugate() for b in range(N)] for a in range(N)]
    Lc = [[acb(0)] * N for _ in range(N)]
    for j in range(N):
        s = Gc[j][j]
        for p in range(j):
            s -= Lc[j][p] * Lc[j][p].conjugate()
        d = s.real.sqrt()
        Lc[j][j] = acb(d)
        for i in range(j + 1, N):
            s = Gc[i][j]
            for p in range(j):
                s -= Lc[i][p] * Lc[j][p].conjugate()
            Lc[i][j] = s / d
    Linv = acb_mat(Lc).inv()
    # Gc = Lc Lc^* with Gc[a][b] = <f_b,f_a>.  u = f Lc^{-*}: u_m = sum_j conj(Linv[m][j]) f_j.
    A = acb_mat([[Linv[m, j].conjugate() for j in range(N)] for m in range(N)])
    Fp = acb_mat([F[perm[a]] for a in range(N)])
    V = A * Fp
    sup = 0.0; lam = 0.0; worst = -1
    for i in range(ngrid):
        col = [float(abs(V[m, i]).mid()) for m in range(N)]
        mx = max(col)
        if mx > sup:
            sup = mx; worst = col.index(mx)
        lam = max(lam, sum(x * x for x in col) / N)
    rad = max(float(abs(V[m, i]).rad()) for m in range(N) for i in range(0, ngrid, 40))
    # orthonormality check on a few pairs is implicit in Cholesky; report radius
    return sup, worst, lam ** 0.5, rad

if __name__ == "__main__":
    order = sys.argv[1]; L = float(sys.argv[2]); prec = int(sys.argv[3])
    ns = [int(s) for s in sys.argv[4].split(",")]
    rs = [float(s) for s in sys.argv[5].split(",")]
    tag = sys.argv[6] if len(sys.argv) > 6 else ""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"gs_orders_{order}_L{L:g}{tag}.txt")
    with open(path, "a") as out:
        def say(s):
            print(s, flush=True); out.write(s + "\n"); out.flush()
        say(f"# order={order} L={L} prec={prec}: n, D/n, sup_I GS, index of worst function (in the order), lambda, radius")
        for n in ns:
            for r in rs:
                t0 = time.time()
                a, w, lam, rad = gs_sup(order, n, r * n, L, prec)
                say(f"n={n:4d} D/n={r:5.2f} sup={a:8.4f} worst={w:4d} lam={lam:6.4f} rad={rad:.1e} {time.time()-t0:6.1f}s")
