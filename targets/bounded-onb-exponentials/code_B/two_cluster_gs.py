"""Two clusters H = P_{n-1} + e_D P_{n-1}, weight W_L = semicircle on [1/2-L/2, 1/2+L/2], blocks U_k(t) and
e^{i Lam t} U_l(t) (Lam = D L/2; the unimodular factor e^{iD/2} is dropped), exact cross-Gram
  X_{kl} = <e^{i Lam t} U_l, U_k> = (2/Lam) sum_{j<=min(k,l)} i^{m_j} (m_j+1) J_{m_j+1}(Lam),  m_j = |k-l| + 2j
(paper, Lemma lem:cheb(b)).  Reports on a grid of I (|t| <= 1/L):
  GS   = sup of the Gram-Schmidt basis in the order U_0..U_{n-1}, e U_0..e U_{n-1};
  LR   = sup of {U_k} together with the Loewdin-orthonormalised remainders r_l = eU_l - Pi(eU_l), Gram I - X^*X;
  lam  = barrier sup_I (K(x,x)/N)^{1/2};  smin = smallest eigenvalue of I - X^*X;  eta = ||X^*X||_{1->1}.
mpmath with dps digits (Gram matrices are ill-conditioned).  Usage: python3 two_cluster_gs.py L dps n1,n2 r1,r2,...
Evidence only."""
import os, sys, time
import mpmath as mp
import numpy as np

def run(n, D, L, dps, ngrid=161):
    mp.mp.dps = dps
    L = mp.mpf(L); D = mp.mpf(D)
    Lam = D * L / 2
    J = [mp.besselj(nu, Lam) for nu in range(0, 2 * n + 2)]
    ipow = [mp.mpc(1), mp.mpc(0, 1), mp.mpc(-1), mp.mpc(0, -1)]
    X = mp.matrix(n, n)
    for k in range(n):
        for l in range(n):
            s = mp.mpc(0)
            for j in range(min(k, l) + 1):
                m = abs(k - l) + 2 * j
                s += ipow[m % 4] * (m + 1) * J[m + 1]
            X[k, l] = 2 * s / Lam
    N = 2 * n
    G = mp.eye(N) * mp.mpc(1)
    for k in range(n):
        for l in range(n):
            G[k, n + l] = X[k, l]
            G[n + l, k] = mp.conj(X[k, l])
    Lc = mp.cholesky(G)
    Linv = mp.inverse(Lc)
    XX = X.H * X
    E, Q = mp.eighe(mp.eye(n) - XX)
    smin = min(E)
    Ar = Q * mp.diag([1 / mp.sqrt(e) for e in E]) * Q.H
    eta = max(mp.fsum(abs(XX[i, j]) for i in range(n)) for j in range(n))
    gs_sup = 0.0; lr_sup = 0.0; lam = 0.0
    for i in range(ngrid):
        t = -1 / L + 2 * mp.mpf(i) / ((ngrid - 1) * L)
        phi = mp.acos(t)
        Uv = [mp.sin((k + 1) * phi) / mp.sin(phi) for k in range(n)]
        ex = mp.expj(Lam * t)
        f = Uv + [ex * u for u in Uv]
        # GS: u_m = sum_{j<=m} conj(Linv[m,j]) f_j
        vals = []
        for m in range(N):
            vals.append(abs(mp.fsum(mp.conj(Linv[m, j]) * f[j] for j in range(m + 1))))
        gs_sup = max(gs_sup, float(max(vals)))
        lam = max(lam, float(mp.fsum(v * v for v in vals)) / N)
        # remainders r_l = ex*U_l - sum_k X[k,l] U_k, then Loewdin
        r = [f[n + l] - mp.fsum(X[k, l] * Uv[k] for k in range(n)) for l in range(n)]
        lr = [abs(mp.fsum(r[l] * Ar[l, j] for l in range(n))) for j in range(n)]
        lr_sup = max(lr_sup, float(max(lr)), float(max(abs(u) for u in Uv)))
    return gs_sup, lr_sup, lam ** 0.5, smin, eta

if __name__ == "__main__":
    L = float(sys.argv[1]); dps = int(sys.argv[2])
    ns = [int(s) for s in sys.argv[3].split(",")]
    rs = [float(s) for s in sys.argv[4].split(",")]
    tag = sys.argv[5] if len(sys.argv) > 5 else ""
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"two_cluster_gs_L{L:g}{tag}.txt")
    out = open(fn, "a")
    def say(s=""):
        print(s, flush=True); out.write(s + "\n"); out.flush()
    say(f"# L = {L}, dps = {dps};  columns: n, D/n, GS, LR, lambda, smin(I - X*X), ||X*X||_1->1, time")
    for n in ns:
        for r in rs:
            t0 = time.time()
            gs, lr, lam, smin, eta = run(n, r * n, L, dps)
            say(f"n={n:3d} D/n={r:5.2f}  GS={gs:8.4f}  LR={lr:8.4f}  lam={lam:6.4f}  smin={mp.nstr(smin, 3):>10s}  "
                f"eta={mp.nstr(eta, 4):>8s}  {time.time() - t0:6.1f}s")
    out.close()
