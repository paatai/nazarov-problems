# Curated by Paata Ivanisvili
# Checks of exact formulas of the paper on finite atomic measures and in exact arithmetic (evidence only, own code).
# (1) Section 5: Lemma 5.1(c), Lemma 5.2(a),(c), Lemma 5.3(b),(c), formulas (5.1)-(5.5) with random atomic measures mu
# (2) Theorem 7 and formula (17.4) for random matrices X on L^2(mu); Lemma 17.1; Corollary 8 (transposition)
# (3) Lemma 10.1 in rational arithmetic: matrix, sums, rank of the derivative, determinant -2310
# (4) formula (11.4) and the vanishing sums of Section 13 are tested in check_tree.py
# (5) Theorem 6: the numbers rho_i, S_m -> log 2; Remark after Lemma 15.1
import numpy as np, sympy as sp
from fractions import Fraction as Fr
rng = np.random.default_rng(12345)

def setting(n):
    x = np.sort(rng.uniform(0, 2 * np.pi, n)); m = rng.dirichlet(np.ones(n) * 0.7) + 1e-3; m /= m.sum()
    s = np.sqrt(m)                                   # orthonormal basis: f <-> f(x_i) s_i
    U = np.diag(np.exp(1j * x)); one = s.astype(complex)
    V = (np.eye(n) - 2 * np.outer(one, one.conj())) @ U
    lam, W = np.linalg.eig(V); W, _ = np.linalg.qr(W[:, np.argsort(np.angle(lam))]); lam = np.sort_complex(lam)
    # eigenvalues and eigenvectors, recomputed consistently
    lam, W = np.linalg.eig(V); W = W / np.linalg.norm(W, axis=0)
    w = np.angle(lam); c = W.conj().T @ one; nu = np.abs(c) ** 2
    # Phi: L^2(nu) -> L^2(mu), 1 -> 1, multiplication by e^{iw} -> V.  In orthonormal bases: Phi delta_k/sqrt(nu_k) = phase * W_k
    P = W * (c / np.abs(c)); sn = np.sqrt(nu)
    assert np.allclose(P @ sn, one) and np.allclose(P.conj().T @ P, np.eye(n), atol=1e-9)
    return x, m, s, U, one, V, w, nu, sn, P

worst = {}
def rec(k, v): worst[k] = max(worst.get(k, 0), float(v))
for trial in range(40):
    n = int(rng.integers(4, 11)); x, m, s, U, one, V, w, nu, sn, P = setting(n)
    e = lambda k: np.exp(1j * k * x); c = lambda k: (m * e(k)).sum()
    G = lambda pts, wt, z: (wt * (np.exp(1j * pts) + z) / (np.exp(1j * pts) - z)).sum()
    z0 = 0.7 * np.exp(1j * rng.uniform(0, 6.28)); rec('5.1(c) G_mu G_nu = 1', abs(G(x, m, z0) * G(w, nu, z0) - 1))
    def Cn(k, ww): return sum(m[i] * ((np.exp(1j * k * x[i]) - np.exp(1j * k * ww)) / np.tan((x[i] - ww) / 2)) for i in range(n))
    N = int(rng.integers(1, 9))
    C = {k: np.array([Cn(k, ww) for ww in w]) for k in range(0, N + 2)}
    for k in range(1, N + 2):                         # 5.1(a): Phi^* e_k = c_k - i C_k
        rec('5.1(a)', np.abs((P.conj().T @ (e(k) * s)) / sn - (c(k) - 1j * C[k])).max())
    dw = w[:, None] - w[None, :]
    with np.errstate(all='ignore'):
        Pn = {k: (C[k][:, None] - C[k][None, :]) / (4 * np.sin(dw / 2)) for k in C}
    off = ~np.eye(n, dtype=bool)
    # 5.2(a): kernel of U^N in L^2(nu)
    KN = P.conj().T @ np.linalg.matrix_power(U, N) @ P - np.diag(np.exp(1j * N * w))
    ker = KN / np.outer(sn, sn)                       # kernel kappa_N(z,w) with respect to nu
    rec('5.2(a) |kappa_N| = 4|P_N|', np.abs(np.abs(ker[off]) - 4 * np.abs(Pn[N].T[off])).max() / max(1, np.abs(ker[off]).max()))
    rec('5.2(a) |P_1| = 1/2', np.abs(np.abs(Pn[1][off]) - .5).max())
    # 5.2(c): the two Hilbert-Schmidt norms
    ph = lambda u: np.cos(3 * u) + .3 * np.sin(u)     # any real smooth function
    Ct = np.array([sum(nu[k] * ((ph(w[k]) - ph(xx)) / np.tan((w[k] - xx) / 2)) for k in range(n)) for xx in x])
    dx = x[:, None] - x[None, :]
    with np.errstate(all='ignore'): kphi = (Ct[:, None] - Ct[None, :]) / np.sin(dx / 2)
    L = 16 * (np.outer(nu, nu)[off] * np.abs(Pn[N][off]) ** 2 * (ph(w)[:, None] - ph(w)[None, :])[off] ** 2).sum()
    E = np.exp(1j * N * x); R = (np.outer(m, m)[off] * np.abs(E[:, None] - E[None, :])[off] ** 2 * np.abs(kphi[off]) ** 2).sum()
    rec('5.2(c), formula (5.3)', abs(L - R) / max(L, 1e-9))
    # 5.3: one-sided Cauchy operators
    S = rng.permutation(n); A, B = S[: n // 2], S[n // 2:]; al = np.zeros(n); be = np.zeros(n); al[A] = rng.uniform(0, 2, len(A)); be[B] = rng.uniform(0, 2, len(B))
    with np.errstate(all='ignore'): kT = 1j * be[:, None] * al[None, :] / (1 - np.exp(1j * (w[:, None] - w[None, :])))
    kT[~np.isfinite(kT)] = 0; kT[np.eye(n, dtype=bool)] = 0
    T = kT * np.outer(sn, sn); X = P @ T @ P.conj().T
    comm = X @ U - U @ X; sv = np.linalg.svd(comm, compute_uv=False); rec('5.3(b) 4th singular value of [X,U]', sv[3] / sv[0] if n > 3 else 0)
    D = sum(np.linalg.matrix_power(U, k) @ X @ np.linalg.matrix_power(U.conj(), k) - np.linalg.matrix_power(U.conj(), k) @ X @ np.linalg.matrix_power(U, k) for k in range(1, N + 1)) / N
    val = -(one.conj() @ D @ one).imag
    Pi = lambda k: sum(be[i] * al[j] * abs(Pn[k][j, i]) ** 2 * nu[i] * nu[j] for i in range(n) for j in range(n) if i != j)
    rec('5.3(c) exact formula', abs(val - 2 / N * (Pi(N) + Pi(N + 1) - Pi(1))) / max(1e-6, abs(val)))
    rec('5.3(c) Pi_1', abs(Pi(1) - .25 * (al * nu).sum() * (be * nu).sum()))
    # kernel of D_N(X), Section 1.5
    X2 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); K2 = X2 @ U - U @ X2
    D2 = sum(np.linalg.matrix_power(U, k) @ X2 @ np.linalg.matrix_power(U.conj(), k) - np.linalg.matrix_power(U.conj(), k) @ X2 @ np.linalg.matrix_power(U, k) for k in range(1, N + 1)) / N
    with np.errstate(all='ignore'): GN = np.sin((N + 1) * dx / 2) * np.sin(N * dx / 2) / (N * np.sin(dx / 2) ** 2)
    pred = -np.exp(-1j * (x[:, None] + x[None, :]) / 2) * K2 * GN
    rec('Section 1.5: kernel of D_N', np.abs((D2 - pred)[off]).max())
    # Theorem 7: X2 has a commutator of rank <= n; write it as sum (., a_j) b_j
    u, sg, vh = np.linalg.svd(K2); bs = [u[:, j] * sg[j] for j in range(n)]; as_ = [vh[j].conj() for j in range(n)]
    rec('Lemma 17.1', np.abs(sum(as_[j].conj() * bs[j] for j in range(n)) / m).max())
    m0 = (X2 @ one) / s; Y = np.diag(m0).astype(complex)
    for j in range(n):
        alj = .5 * np.conj((P.conj().T @ V @ as_[j]) / sn); aV = P @ np.diag(alj) @ P.conj().T
        Y += np.diag(bs[j] / s) @ aV
        lhs = aV @ U - U @ aV; em1 = e(-1) * s; rhs = 2 * np.outer(aV @ one, em1.conj()) + np.outer(one, as_[j].conj())
        rec('(17.4)', np.abs(lhs - rhs).max() / max(1, np.abs(lhs).max()))
    rec('Theorem 7, (1.4)', np.abs(Y - X2).max() / np.abs(X2).max())
    ga = rng.normal(size=n) + 1j * rng.normal(size=n); aV = P @ np.diag(ga) @ P.conj().T
    rec('Corollary 8: alpha(V)^t = U alpha(V) U^-1', np.abs(aV.T - U @ aV @ U.conj()).max() / np.abs(aV).max())
print("(1),(2) largest deviations over 40 random atomic measures:")
for k, v in worst.items(): print(f"   {k:45s} {v:.1e}")

# (3)
t = [-12, -3, 4, 6]; a = [6, 7, 0, 0]; h = [86, 15, 22, 40]; g = [Fr(1, v) for v in t]
assert sum(Fr(1, v) for v in t) == 0
K = [[None if i == j else (Fr(a[i] - a[j]) + h[j] * (g[i] - g[j])) / (t[i] - t[j]) for j in range(4)] for i in range(4)]
M36 = [[0 if i == j else 36 * K[i][j] for j in range(4)] for i in range(4)]
assert M36 == [[0, -11, 3, 8], [-82, 0, 30, 52], [51, 9, 0, -60], [31, 2, -33, 0]]
assert all(sum(r) == 0 for r in M36) and all(sum(M36[i][j] for i in range(4)) == 0 for j in range(4))
sg = sum((1 if t[i] > t[j] else -1) * K[i][j] for i in range(4) for j in range(4) if i != j); assert sg == Fr(-11, 9)
sa, sgv, sh = sp.symbols('a0:4'), sp.symbols('g0:4'), sp.symbols('h0:4'); var = list(sa) + list(sgv) + list(sh)
Ks = lambda i, j: (sa[i] - sa[j] + sh[j] * (sgv[i] - sgv[j])) / sp.Integer(t[i] - t[j])
Lam = sp.Matrix([sum(Ks(i, j) for j in range(4) if j != i) for i in range(4)] + [sum(Ks(i, j) for i in range(4) if i != j) for j in range(4)])
J = Lam.jacobian(var).subs(dict(zip(var, a + [sp.Rational(1, v) for v in t] + h)))
det = sp.Matrix([[4, -1, -9], [23, -25, 83], [1, 4, -2]]).det()
print(f"(3) Lemma 10.1: matrix, zero sums, sum with signs {sg}, rank of the derivative {J.rank()} (dimension of R is 7), determinant {det}")

# (5)
def rho(i):
    s = 0.0; kk = np.arange((3 ** i - 1) // 2 + 1, (3 ** (i + 1) - 1) // 2 + 1)
    r = ((kk + 1) % 3) - 1; return (r * np.log((kk + .5) / (kk - .5))).sum()
S = np.cumsum([rho(i) for i in range(12)]); print("(5) S_m:", np.round(S[[0, 1, 2, 5, 11]], 9), " log 2 =", round(float(np.log(2)), 9))
