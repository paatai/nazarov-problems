"""Degree-order GS of the remainders: g_m = (I - Pi)(E p_m) with p_m = sum_l A[m,l] U_l (the orthonormal polynomials of
the Schur-complement form <p,q>_* = <(I-Pi)Ep, (I-Pi)Eq>).  Reports sup_I |p_m|, ||p_m||_{W} (= (1 + ||Pi(E p_m)||^2)^{1/2}),
sup_I |Pi(E p_m)|, sup_I |g_m|, and sup_{|t|<=a} |p_m| for a few a (where p_m starts to grow).  flint ball arithmetic.
Evidence only.  Usage: python3 gs_polys.py n r prec"""
import sys, os
import flint
from flint import acb, arb, acb_mat

n = int(sys.argv[1]); r = float(sys.argv[2]); prec = int(sys.argv[3]); D = r * n
flint.ctx.prec = prec
Lam = arb(3) * arb(D) / 2
J = [Lam.bessel_j(nu) for nu in range(2 * n + 4)]
ip = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
def c(m):
    a = abs(m)
    v = J[a] if (m >= 0 or a % 2 == 0) else -J[a]
    return ip[m % 4] * v
X = acb_mat([[c(k - l) - c(k + l + 2) for l in range(n)] for k in range(n)])
G = acb_mat([[acb(1) if a == b else acb(0) for b in range(n)] for a in range(n)]) - X.conjugate().transpose() * X           # G[l',l] = <r_l, r_l'>
Lc = [[acb(0)] * n for _ in range(n)]
for j in range(n):
    s = G[j, j]
    for p in range(j):
        s -= Lc[j][p] * Lc[j][p].conjugate()
    d = s.real.sqrt(); Lc[j][j] = acb(d)
    for i in range(j + 1, n):
        s = G[i, j]
        for p in range(j):
            s -= Lc[i][p] * Lc[j][p].conjugate()
        Lc[i][j] = s / d
Linv = acb_mat(Lc).inv()
A = acb_mat([[Linv[m, j].conjugate() for j in range(n)] for m in range(n)])     # p_m = sum_l A[m,l] U_l
PiC = A * X.transpose()        # Pi(E p_m) = sum_k (sum_l A[m,l] X[k,l]) U_k
def grid(a, N):
    return [arb(-a) + 2 * arb(a) * arb(i) / (N - 1) for i in range(N)]
def Uvals(ts):
    F = []
    for t in ts:
        phi = t.acos(); sp = phi.sin()
        F.append([((k + 1) * phi).sin() / sp for k in range(n)])
    return acb_mat([[acb(F[i][k]) for i in range(len(ts))] for k in range(n)])   # rows k
tI = grid(arb(1) / 3, 161)
UI = Uvals(tI)
PI = A * UI; QI = PiC * UI
ex = [acb(0, Lam * t).exp() for t in tI]
rows = []
for m in range(n):
    supp = max(float(abs(PI[m, i]).mid()) for i in range(len(tI)))
    supq = max(float(abs(QI[m, i]).mid()) for i in range(len(tI)))
    supg = max(float(abs(ex[i] * PI[m, i] - QI[m, i]).mid()) for i in range(len(tI)))
    nrm = sum(float(abs(A[m, l]).mid()) ** 2 for l in range(n)) ** 0.5
    rows.append((m, supp, supq, supg, nrm))
outer = {}
for a in ("0.6", "0.8", "0.9", "0.97"):
    ta = grid(arb(a), 121); Ua = Uvals(ta); Pa = A * Ua
    outer[a] = [max(float(abs(Pa[m, i]).mid()) for i in range(len(ta))) for m in range(n)]
rad = max(float(abs(PI[m, i]).rad()) for m in range(n) for i in range(0, len(tI), 20))
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gs_polys.txt")
with open(path, "a") as f:
    def say(x):
        print(x, flush=True); f.write(x + "\n")
    say(f"# n={n} D/n={r} prec={prec} radius {rad:.1e}.  m: sup_I|p_m|, sup_I|Pi(E p_m)|, sup_I|g_m|, ||p_m||, "
        f"sup_(|t|<=0.6,0.8,0.9,0.97)|p_m|")
    for (m, a, b, g, nr) in rows:
        if m % max(1, n // 16) == 0 or m >= n - 4:
            say(f"m={m:3d} {a:7.3f} {b:7.3f} {g:6.3f} {nr:9.2e}  " + " ".join(f"{outer[k][m]:9.2e}" for k in outer))
    say(f"# max over m: sup_I|p_m| = {max(x[1] for x in rows):.3f}, sup_I|Pi(E p_m)| = {max(x[2] for x in rows):.3f}, "
        f"sup_I|g_m| = {max(x[3] for x in rows):.3f}, max ||p_m|| = {max(x[4] for x in rows):.2e}")
