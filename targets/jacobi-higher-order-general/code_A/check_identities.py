# Curated by Paata Ivanisvili
# Exact identities of the proof of Theorem A (block size m), random symmetric blocks, double precision:
#  (1) k_i = -S_i - H_{i-1};  (2) a_{i-1} = (Y_i - X_i - S_i)/4;  (3) W_i = [D_{i+1}, sigma_{i+1}]/4;
#  (4) w_i = (-1)^{i+1}([D_{i+1},B_{i+1}]/2 + rho_i);  (5) s_i = (-1)^{i+1} {A_i,tau_i}/2;  (6) 2 b_i = {A_{i+1}, D_{i+1}+D_{i+2}}/2;
#  (7) 6tr(S b^2) + (3/2)tr(S s^2) - 6 tr(b[w,s]) = (3/2)||(B+iD)(v+iu)||_F^2 - 3 tr(rho[v,u])   (S = S_{i+1}, B = B_{i+1}, D = D_{i+1})
#  (8) leading cubic form C^0 at X=Y=Z=0 and the two-site average (random data on the constraint set).
import numpy as np
rng = np.random.default_rng(1); m = 3; n = 12; I = np.eye(m)
sym = lambda x: (x + x.T) / 2; c = lambda x, y: x @ y - y @ x; ac = lambda x, y: x @ y + y @ x; tr = np.trace
A = [I + 0.3 * sym(rng.normal(size=(m, m))) for _ in range(n)]; B = [0.3 * sym(rng.normal(size=(m, m))) for _ in range(n)]
al = [a - I for a in A]
H = [A[i] @ A[i + 1] + A[i + 1] @ A[i] - 2 * I for i in range(n - 1)]; h = [x / 2 for x in H]
D = [None] + [A[i - 1] - A[i] for i in range(1, n)]; S = [None] + [D[i] @ D[i] + B[i] @ B[i] for i in range(1, n)]
k = [None] + [2 * I - A[i - 1] @ A[i - 1] - A[i] @ A[i] - B[i] @ B[i] for i in range(1, n)]
mu = [(-1) ** (i + 1) * (B[i] @ A[i] + A[i] @ B[i + 1]) for i in range(n - 1)]
Lam = [A[i] @ A[i + 1] - I for i in range(n - 1)]; W = [(L - L.T) / 2 for L in Lam]
X = {i: k[i] - h[i] - h[i - 2] for i in range(2, n - 1)}; Y = {i: h[i] - h[i - 2] for i in range(2, n - 1)}
Z = {i: mu[i + 1].T - mu[i] for i in range(n - 2)}
a = {i: (h[i] + h[i + 1]) / 2 for i in range(n - 2)}; b = {i: (h[i] - h[i + 1]) / 2 for i in range(n - 2)}
sg = {i: al[i - 1] + al[i] for i in range(1, n)}; tau = {i: B[i] + B[i + 1] for i in range(n - 1)}
s = {i: sym(mu[i]) for i in range(n - 1)}; w = {i: (mu[i] - mu[i].T) / 2 for i in range(n - 1)}
err = lambda x: float(np.abs(x).max())
print("(1)", max(err(k[i] + S[i] + H[i - 1]) for i in range(1, n - 1)))
print("(2)", max(err(a[i - 1] - (Y[i] - X[i] - S[i]) / 4) for i in range(2, n - 1)))
print("(3)", max(err(W[i] - c(D[i + 1], sg[i + 1]) / 4) for i in range(n - 2)))
rho = {i: c(sg[i + 1], B[i + 1]) / 2 - c(D[i + 1] + sg[i + 1], tau[i]) / 4 for i in range(n - 2)}
print("(4)", max(err(w[i] - (-1) ** (i + 1) * (c(D[i + 1], B[i + 1]) / 2 + rho[i])) for i in range(n - 2)))
print("(5)", max(err(s[i] - (-1) ** (i + 1) * ac(A[i], tau[i]) / 2) for i in range(n - 1)))
print("(6)", max(err(2 * b[i] - ac(A[i + 1], D[i + 1] + D[i + 2]) / 2) for i in range(n - 3)))
dev7 = 0
for i in range(n - 3):
    u, v = 2 * b[i], (-1) ** (i + 1) * s[i]; Sn = S[i + 1]; P = (B[i + 1] + 1j * D[i + 1]) @ (v + 1j * u)
    lhs = 6 * tr(Sn @ b[i] @ b[i]) + 1.5 * tr(Sn @ s[i] @ s[i]) - 6 * tr(b[i] @ c(w[i], s[i]))
    rhs = 1.5 * np.sum(np.abs(P) ** 2) - 3 * tr(rho[i] @ c(v, u)); dev7 = max(dev7, abs(lhs - rhs))
print("(7)", dev7)
# (8) leading cubic form: k=2h, mu_{i-1} = mu^T, mu_{i+1} = mu^T, Lam_i = h+W, Lam_{i-2} = h+W'
hh = sym(rng.normal(size=(m, m))); mm = rng.normal(size=(m, m)); Wa = rng.normal(size=(m, m)); Wa = (Wa - Wa.T) / 2
Wb = rng.normal(size=(m, m)); Wb = (Wb - Wb.T) / 2; kk = 2 * hh; Li, Lj = hh + Wa, hh + Wb
C = (-tr(kk @ kk @ kk) / 3 - tr(kk @ (mm @ mm.T + mm @ mm.T)) - tr(kk @ (Li @ Li.T + Lj.T @ Lj))
     - 2 * tr(mm @ mm.T @ Li.T) - 4 / 3 * tr(Li @ Li @ Li))
C0 = -8 * tr(hh @ hh @ hh) - 6 * tr(hh @ mm @ mm.T) + 2 * tr(hh @ (Wb @ Wb - Wa @ Wa))
print("(8a)", abs(C - C0))
aa = sym(rng.normal(size=(m, m))); bb = sym(rng.normal(size=(m, m))); mu0 = rng.normal(size=(m, m))
ss, ww = sym(mu0), (mu0 - mu0.T) / 2
lhs = 0.5 * (8 * tr(np.linalg.matrix_power(aa + bb, 3)) + 8 * tr(np.linalg.matrix_power(aa - bb, 3))
             + 6 * tr((aa + bb) @ mu0 @ mu0.T) + 6 * tr((aa - bb) @ mu0.T @ mu0))
rhs = 8 * tr(aa @ aa @ aa) + 24 * tr(aa @ bb @ bb) + 6 * tr(aa @ (ss @ ss + ww @ ww.T)) + 6 * tr(bb @ c(ww, ss))
print("(8b)", abs(lhs - rhs))
