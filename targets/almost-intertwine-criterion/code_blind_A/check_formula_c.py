# Curated by Paata Ivanisvili
"""Numerical check of the identities used in blind_reconstruction_A.md (problem N013).

Random unitary matrices U1 (d1 x d1), U2 (d2 x d2), random complex A (d1 x r), B (d2 x r), K = B A*.

(1) formula (c):  ||S_n||^2 = rho(T_n(M_A) T_n(M_B)),  S_n = sum_{k<n} U2^{-k-1} K U1^k,
    T_n(M) has the r x r block  int zeta^{l-k} dM  in block row l and block column k.
    The matrix measures are computed from the eigenvectors of U1, U2 (not from powers of U1, U2),
    so both sides are computed independently.
(2) negative controls: the same formula with a wrong convention in ONE of the two factors must fail.
(3) S_n U1 - U2 S_n = U2^{-n} K U1^n - K,  R_t U1 - U2 R_t = -K + (1-t) sum_{k>=1} t^{k-1} U2^{-k} K U1^k.
(4) m <= s <= 2m and m <= sup_t ||R_t|| <= 2m (generic case: disjoint spectra, unique solution).
"""
import numpy as np

rng = np.random.default_rng(20261229)


def haar(d):
    z = (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2)
    q, rr = np.linalg.qr(z)
    ph = np.diag(rr) / np.abs(np.diag(rr))
    return q * ph


def cmat(m, n):
    return rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))


def measure(U, A):
    """atoms lambda_j and masses M_j = A* E_j A of the matrix spectral measure (U normal, simple spectrum)"""
    lam, V = np.linalg.eig(U)
    V, _ = np.linalg.qr(V)            # eigenvectors of a normal matrix with simple spectrum are orthogonal
    lam = np.array([np.vdot(V[:, j], U @ V[:, j]) for j in range(len(lam))])
    c = V.conj().T @ A                # row j: v_j* A
    masses = [np.outer(c[j].conj(), c[j]) for j in range(len(lam))]   # A* v_j v_j* A
    return lam, masses


def T(n, lam, masses, sign=1, transpose=False):
    r = masses[0].shape[0]
    out = np.zeros((n * r, n * r), complex)
    for l in range(n):
        for k in range(n):
            blk = sum((z ** (sign * (l - k))) * (M.T if transpose else M) for z, M in zip(lam, masses))
            out[l * r:(l + 1) * r, k * r:(k + 1) * r] = blk
    return out


def rho(M):
    return np.max(np.abs(np.linalg.eigvals(M)))


def S(n, U1, U2, K):
    U2i = U2.conj().T
    out = np.zeros_like(K)
    left, right = U2i.copy(), np.eye(U1.shape[0], dtype=complex)
    for _ in range(n):
        out = out + left @ K @ right
        left = left @ U2i
        right = right @ U1
    return out


print("(1) formula (c); (2) negative controls (relative deviation when one factor uses a wrong convention)")
print(" r  d1 d2  n   ||S_n||^2        rho(T_n(M_A)T_n(M_B))  rel.err    ctrl:l<->k   ctrl:M^T")
worst = 0.0
for r in (1, 2, 3):
    for (d1, d2) in ((4, 5), (7, 3), (9, 9)):
        for n in (1, 2, 5, 11):
            U1, U2, A, B = haar(d1), haar(d2), cmat(d1, r), cmat(d2, r)
            K = B @ A.conj().T
            lhs = np.linalg.norm(S(n, U1, U2, K), 2) ** 2
            la, Ma = measure(U1, A)
            lb, Mb = measure(U2, B)
            TA, TB = T(n, la, Ma), T(n, lb, Mb)
            rhs = rho(TA @ TB)
            c1 = rho(TA @ T(n, lb, Mb, sign=-1))
            c2 = rho(TA @ T(n, lb, Mb, transpose=True))
            err = abs(lhs - rhs) / lhs
            worst = max(worst, err)
            print(f"{r:2d} {d1:3d}{d2:3d} {n:3d}  {lhs:16.10f}  {rhs:16.10f}  {err:8.1e}   "
                  f"{abs(c1 - lhs) / lhs:9.2e}   {abs(c2 - lhs) / lhs:9.2e}")
print("largest relative error in formula (c):", f"{worst:.2e}")

print("\n(3) algebraic identities, largest error over random examples")
e1 = e2 = e3 = 0.0
for _ in range(50):
    d1, d2 = rng.integers(1, 8, 2)
    U1, U2, K = haar(d1), haar(d2), cmat(d2, d1)
    U2i = U2.conj().T
    n = int(rng.integers(1, 12))
    Sn = S(n, U1, U2, K)
    lhs = Sn @ U1 - U2 @ Sn
    rhs = np.linalg.matrix_power(U2i, n) @ K @ np.linalg.matrix_power(U1, n) - K
    e1 = max(e1, np.linalg.norm(lhs - rhs))
    t = rng.uniform(0.1, 0.9)
    N = int(np.ceil(np.log(1e-17) / np.log(t))) + 5
    R = sum(t ** k * np.linalg.matrix_power(U2i, k + 1) @ K @ np.linalg.matrix_power(U1, k) for k in range(N))
    Q = sum(t ** (k - 1) * np.linalg.matrix_power(U2i, k) @ K @ np.linalg.matrix_power(U1, k) for k in range(1, N))
    e2 = max(e2, np.linalg.norm(R @ U1 - U2 @ R - (-K + (1 - t) * Q)))
    e3 = max(e3, np.linalg.norm(Q - U2 @ (R - U2i @ K) / t))
print(f"S_n identity {e1:.1e}, R_t identity {e2:.1e}, tail identity {e3:.1e}")

print("\n(4) m <= s <= 2m, m <= sup||R_t|| <= 2m; unique solution X (disjoint spectra)")
rmin, rmax, qmin, qmax = 9, 0, 9, 0
for _ in range(200):
    d1, d2 = rng.integers(1, 5, 2)
    U1, U2 = haar(d1), haar(d2)
    X = cmat(d2, d1)
    K = X @ U1 - U2 @ X
    m = np.linalg.norm(X, 2)
    s = 0.0
    P2, P1 = np.eye(d2, dtype=complex), np.eye(d1, dtype=complex)
    for n in range(1, 400):
        P2, P1 = U2.conj().T @ P2, P1 @ U1
        s = max(s, np.linalg.norm(P2 @ X @ P1 - X, 2))
    # R_t in the eigenbases: matrix unit (j,i) is multiplied by  conj(w_j) / (1 - t conj(w_j) z_i)
    z, V1 = np.linalg.eig(U1); V1, _ = np.linalg.qr(V1)
    w, V2 = np.linalg.eig(U2); V2, _ = np.linalg.qr(V2)
    z = np.array([np.vdot(V1[:, j], U1 @ V1[:, j]) for j in range(d1)])
    w = np.array([np.vdot(V2[:, j], U2 @ V2[:, j]) for j in range(d2)])
    Kh = V2.conj().T @ K @ V1
    q = 0.0
    for t in 1 - np.logspace(-6, -0.01, 60):
        q = max(q, np.linalg.norm(Kh * (w.conj()[:, None] / (1 - t * w.conj()[:, None] * z[None, :])), 2))
    rmin, rmax = min(rmin, s / m), max(rmax, s / m)
    qmin, qmax = min(qmin, q / m), max(qmax, q / m)
print(f"s/m in [{rmin:.4f}, {rmax:.4f}] (must be in [1, 2]);  sup||R_t||/m in [{qmin:.4f}, {qmax:.4f}] (must be in [1, 2])")
