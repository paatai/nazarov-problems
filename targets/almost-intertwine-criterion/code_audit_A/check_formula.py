# Curated by Paata Ivanisvili
"""Hostile audit of constructor_A.md (N013): every identity of the proof on random data.

T_n(M_A), T_n(M_B) are built from the spectral decomposition (matrix point masses),
S_n and R_t from powers of the operators, so the two sides are independent.
"""
import numpy as np

rng = np.random.default_rng(20261229)


def haar(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / abs(d))


def cgauss(*s):
    return (rng.normal(size=s) + 1j * rng.normal(size=s)) / np.sqrt(2)


def H(a):
    return a.conj().T


def nrm(a):
    return np.linalg.norm(a, 2) if a.size else 0.0


def matrix_measure(U, A):
    """atoms zeta_j and weights W_j = A* P_j A of M_A(E) = A* 1_E(U) A."""
    zeta, V = np.linalg.eig(U)
    V, _ = np.linalg.qr(V)  # U is normal with simple spectrum: the columns are orthonormal
    zeta = np.einsum('ij,ik,kj->j', V.conj(), U, V)
    C = H(A) @ V
    return zeta, np.einsum('ij,kj->jik', C, C.conj())


def block_toeplitz(meas, n, sign=1, blockT=False):
    """((int zeta^{sign (l-k)} dM))_{0<=l,k<n}; blockT: transpose every r x r block."""
    zeta, W = meas
    r = W.shape[1]
    T = np.zeros((n * r, n * r), complex)
    for l in range(n):
        for k in range(n):
            c = np.tensordot(zeta ** (sign * (l - k)), W, axes=(0, 0))
            T[l * r:(l + 1) * r, k * r:(k + 1) * r] = c.T if blockT else c
    return T


def rho(M):
    return max(abs(np.linalg.eigvals(M)))


def S(U1, U2, K, n):
    out = np.zeros_like(K)
    P2 = H(U2)
    P1 = np.eye(U1.shape[0], dtype=complex)
    for _ in range(n):
        out = out + P2 @ K @ P1
        P2 = P2 @ H(U2)
        P1 = P1 @ U1
    return out


def mp(U, n):
    return np.linalg.matrix_power(U if n >= 0 else H(U), abs(n))


# ---------------------------------------------------------------- parts (a) and (b)
err = {}


def note(key, val):
    err[key] = max(err.get(key, 0.0), float(val))


for trial in range(40):
    N1, N2 = rng.integers(2, 9, size=2)
    U1, U2 = haar(N1), haar(N2)
    X = cgauss(N2, N1)
    K = X @ U1 - U2 @ X
    Ss = [None] + [S(U1, U2, K, n) for n in range(1, 14)]
    for n in range(1, 13):
        note('S_n = U2^-n X U1^n - X', nrm(Ss[n] - (mp(U2, -n) @ X @ mp(U1, n) - X)))
        note('S_n U1 - U2 S_n = U2^-n K U1^n - K',
             nrm(Ss[n] @ U1 - U2 @ Ss[n] - (mp(U2, -n) @ K @ mp(U1, n) - K)))
        Y = -sum(Ss[1:n + 1]) / n
        note('Y_n U1 - U2 Y_n = K - (U2 S_{n+1} - K)/n',
             nrm(Y @ U1 - U2 @ Y - (K - (U2 @ Ss[n + 1] - K) / n)))
        note('violation of ||S_n|| <= 2||X||', max(0.0, nrm(Ss[n]) - 2 * nrm(X)))
    # for an arbitrary K (not a priori a commutator) the last identities must also hold
    K2 = cgauss(N2, N1)
    Z = [None] + [S(U1, U2, K2, n) for n in range(1, 14)]
    for n in range(1, 13):
        note('S_n U1 - U2 S_n, arbitrary K',
             nrm(Z[n] @ U1 - U2 @ Z[n] - (mp(U2, -n) @ K2 @ mp(U1, n) - K2)))
    for t in (0.3, 0.7, 0.9):
        kmax = int(np.ceil(-40 / np.log(t)))
        R = sum(t ** k * mp(U2, -k - 1) @ K @ mp(U1, k) for k in range(kmax))
        rhs = -X + (1 - t) * sum(t ** (k - 1) * mp(U2, -k) @ X @ mp(U1, k) for k in range(1, kmax))
        note('R_t = -X + (1-t) sum t^{k-1} U2^-k X U1^k', nrm(R - rhs))
        note('-(R_t U1 - U2 R_t) = K - (1-t) R_t U1', nrm(-(R @ U1 - U2 @ R) - (K - (1 - t) * R @ U1)))
        note('violation of ||R_t|| <= 2||X||', max(0.0, nrm(R) - 2 * nrm(X)))

print('PARTS (a), (b): largest error over all trials')
for k, v in err.items():
    print(f'  {k:52s} {v:.1e}')

# ---------------------------------------------------------------- part (c)
print('\nPART (c): ||S_n||^2 against rho(T_n(M_A) T_n(M_B)); relative error, worst of 40 trials, n = 1..8')
for r in (1, 2, 3):
    worst = 0.0
    wrong = {'transpose/conjugate of T_n(M_A)': [], 'reversed index l-k -> k-l in T_n(M_A)': [],
             'blocks of T_n(M_A) transposed': []}
    for trial in range(40):
        N1, N2 = rng.integers(max(2, r), 10, size=2)
        U1, U2 = haar(N1), haar(N2)
        A, B = cgauss(N1, r), cgauss(N2, r)
        K = B @ H(A)
        ma, mb = matrix_measure(U1, A), matrix_measure(U2, B)
        for n in range(1, 9):
            s2 = nrm(S(U1, U2, K, n)) ** 2
            TA, TB = block_toeplitz(ma, n), block_toeplitz(mb, n)
            worst = max(worst, abs(rho(TA @ TB) - s2) / s2)
            if n >= 3:
                wrong['transpose/conjugate of T_n(M_A)'].append(rho(TA.T @ TB) / s2)
                wrong['reversed index l-k -> k-l in T_n(M_A)'].append(
                    rho(block_toeplitz(ma, n, sign=-1) @ TB) / s2)
                wrong['blocks of T_n(M_A) transposed'].append(
                    rho(block_toeplitz(ma, n, blockT=True) @ TB) / s2)
    print(f'  r={r}: formula of the file: relative error {worst:.1e}')
    for k, v in wrong.items():
        v = np.array(v)
        print(f'       wrong convention, {k:40s} quotient in [{v.min():.3f}, {v.max():.3f}]')

# ---------------------------------------------------------------- degenerate data and any rank
print('\nDEGENERATE A, B (not injective, zero columns, r > dim H_i), n = 1..8')
worst = 0.0
for trial in range(60):
    N1, N2 = rng.integers(1, 6, size=2)
    r = int(rng.integers(1, 5))
    U1, U2 = haar(N1), haar(N2)
    A, B = cgauss(N1, r), cgauss(N2, r)
    if r > 1:
        A[:, -1] = A[:, 0]          # ker A != 0
        if trial % 2:
            B[:, 0] = 0             # ker B != 0
        if trial % 3 == 0:
            B[:, -1] = -B[:, 0]     # cancellation inside K = B A*
    K = B @ H(A)
    ma, mb = matrix_measure(U1, A), matrix_measure(U2, B)
    for n in range(1, 9):
        s2 = nrm(S(U1, U2, K, n)) ** 2
        q = rho(block_toeplitz(ma, n) @ block_toeplitz(mb, n))
        worst = max(worst, abs(q - s2) / (1 + s2))
print(f'  error {worst:.1e}')

print('\nEXTENSION to every bounded K: K = B A* with A = |K|^(1/2), B = V|K|^(1/2) (polar decomposition),')
print('auxiliary space E = H_1; T_n(M_A), T_n(M_B) act on E^n')
worst = 0.0
gauge = 0.0
for trial in range(20):
    N1, N2 = rng.integers(2, 8, size=2)
    U1, U2 = haar(N1), haar(N2)
    K = cgauss(N2, N1)
    u, sv, vh = np.linalg.svd(K, full_matrices=False)
    A = H(vh) @ np.diag(np.sqrt(sv)) @ vh
    B = u @ np.diag(np.sqrt(sv)) @ vh
    assert nrm(B @ H(A) - K) < 1e-12
    ma, mb = matrix_measure(U1, A), matrix_measure(U2, B)
    G = cgauss(N1, N1)
    ma2 = matrix_measure(U1, A @ np.linalg.inv(H(G)))
    mb2 = matrix_measure(U2, B @ G)
    for n in range(1, 6):
        s2 = nrm(S(U1, U2, K, n)) ** 2
        worst = max(worst, abs(rho(block_toeplitz(ma, n) @ block_toeplitz(mb, n)) - s2) / s2)
        gauge = max(gauge, abs(rho(block_toeplitz(ma2, n) @ block_toeplitz(mb2, n)) - s2) / s2)
print(f'  relative error {worst:.1e}; after a change (A,B) -> (A G^-*, B G): {gauge:.1e}')
