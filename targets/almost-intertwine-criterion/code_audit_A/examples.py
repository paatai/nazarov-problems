# Curated by Paata Ivanisvili
"""The criterion sup_n rho(T_n(M_A) T_n(M_B)) < infinity on pairs for which the answer is known.

mu  = law of e^{ix}, x = 2 sum_i w_i 3^{-i}, w_i in {0,1} fair and independent (Cantor measure on [0,1]).
U   = multiplication by z on L^2(mu),  V = U - 2(., zbar)1  (a unitary perturbation of rank one).
nu  = spectral measure of V and the vector 1:  F_nu = 1/F_mu, F = Herglotz function.

E1  X = I,  XU - VX = 2(., zbar)1.  rank 1, X exists, ||X|| = 1 is the least norm.     sup rho <= 4
E2  (., q zbar) instead of (., 2 zbar), q in L^2(mu) unbounded.  rank 1, no bounded X.  rho -> infinity
E3  the pair (mu, mu).  rank 1, no bounded X.                                           rho -> infinity
E4  delta_1 and nu = sum |1-w_k|^2 delta_{w_k}, w_k = exp(2 pi i/2^k).  rank 1, no bounded X;
    but rho is bounded along n = 2^j.
E5  X = V on L^2(mu), VU - UV = 2(., zbar)z - 2(., zbar^2)1.  rank 2, X exists.         sup rho <= 4
E6  the same with + instead of -: the scalar spectral measures of all vectors are those of E5. No X.
E7  X = I, V1 = mult. by z on L^2(Sigma), Sigma a 2x2 singular matrix measure, V2 = V1(I - 2 a a*). sup rho <= 4
E8  Lebesgue measure, X = [P_+, phi], XU - UX = (., conj(phi) zbar)1 - (., zbar)phi.  rank 2.
    X exists iff phi in BMO (Nehari, Fefferman):  phi = log|1-z| (yes),  phi = |1-z|^{-1/4} (no).
"""
import numpy as np
from scipy.linalg import eigh, toeplitz
from scipy.sparse.linalg import LinearOperator, eigs
from scipy.special import gammaln, digamma, gammasgn

PMAX = 1 << 14


def cantor_char(t):
    """E exp(i t x), x = 2 sum w_i 3^{-i}."""
    t = np.asarray(t, float)
    out = np.exp(0.5j * t)
    s = t.copy()
    for _ in range(45):
        s = s / 3
        out = out * np.cos(s)
    return out


def rho_dense(TA, TB):
    w, Q = eigh(TA)
    L = Q * np.sqrt(np.clip(w, 0, None))
    G = L.conj().T @ TB @ L
    N = G.shape[0]
    return eigh((G + G.conj().T) / 2, eigvals_only=True, subset_by_index=[N - 1, N - 1])[0]


def bt(c, n):
    """block Toeplitz matrix with the block c[l-k] at (l,k), c[-p] = c[p]*; c has the shape (P, r, r)."""
    r = c.shape[1]
    T = np.zeros((n * r, n * r), complex)
    for i in range(r):
        for j in range(r):
            T[i::r, j::r] = toeplitz(c[:n, i, j], c[:n, j, i].conj())
    return T


def rho(ca, cb, n):
    if ca.ndim == 1:
        ca, cb = ca[:, None, None], cb[:, None, None]
    r = ca.shape[1]
    if n * r <= 1100:
        return rho_dense(bt(ca, n), bt(cb, n))
    # matrix-free: block Toeplitz products by FFT, largest eigenvalue by Arnoldi
    m = 2 * n

    def sym(c):
        f = np.zeros((m, r, r), complex)
        f[:n] = c[:n]
        f[m - n + 1:] = np.conj(np.transpose(c[1:n][::-1], (0, 2, 1)))
        return np.fft.fft(f, axis=0)

    fa, fb = sym(ca), sym(cb)

    def ap(f, x):
        y = np.zeros((m, r), complex)
        y[:n] = x.reshape(n, r)
        return np.fft.ifft(np.einsum('kij,kj->ki', f, np.fft.fft(y, axis=0)), axis=0)[:n].ravel()

    op = LinearOperator((n * r, n * r), matvec=lambda x: ap(fa, ap(fb, np.asarray(x).ravel())), dtype=complex)
    rng = np.random.default_rng(0)
    v0 = rng.normal(size=n * r) + 1j * rng.normal(size=n * r)
    return abs(eigs(op, k=1, which='LM', v0=v0, tol=1e-5, ncv=40, return_eigenvectors=False)[0])


def dual(c):
    """moments of the measure with the Herglotz function 1/F, F = 1 + 2 sum conj(c_p) z^p (matrices allowed)."""
    c = c if c.ndim == 3 else c[:, None, None]
    P, r = c.shape[0], c.shape[1]
    cs = np.conj(np.transpose(c, (0, 2, 1)))
    d = np.zeros_like(cs)
    d[0] = np.eye(r)
    for p in range(1, P):
        s = np.einsum('kij,kjl->il', cs[1:p], d[1:p][::-1]) if p > 1 else 0
        d[p] = -cs[p] - 2 * s
    out = np.conj(np.transpose(d, (0, 2, 1)))
    return out[:, 0, 0] if r == 1 else out


def table(name, ca, cb, ns, note=''):
    v = [rho(ca, cb, n) for n in ns]
    print(f'{name}\n   ' + '  '.join(f'n={n}: {x:.4g}' for n, x in zip(ns, v)))
    if v[-1] > 1.5 * v[-3]:
        k = len(ns) // 2
        print(f'   growth exponent over the second half: {np.log(v[-1] / v[k]) / np.log(ns[-1] / ns[k]):.3f}  {note}')
    return v


p = np.arange(PMAX)
c = cantor_char(p)
P1 = 1 << 13
d = dual(c[:P1])
ns = [1, 4, 16, 64, 256, 1024, 4096]

print('smallest eigenvalue of T_256(nu) (must be >= 0 up to rounding):',
      f'{eigh(bt(d[:, None, None], 256), eigvals_only=True)[0]:.2e}')

table('E1  rank 1, X = I (rank-one perturbation)', 4 * c, d, ns)
print('   maximum over all n <= 200:', f'{max(rho(4 * c, d, n) for n in range(1, 201)):.10f}', '(4 = 4 m^2, m = 1)')

h = np.zeros(PMAX, complex)      # |q|^2 = 4 h, h = 2^{j/2} on {w_1 = ... = w_j = 0, w_{j+1} = 1}
for j in range(0, 60):
    s = 3.0 ** (-j - 1)
    h += 2 ** (j / 2) * 2.0 ** (-j - 1) * np.exp(2j * p * s) * cantor_char(p * s)
table('E2  rank 1, (q zbar, 1) with unbounded q in L^2(mu): no X', 4 * h, d, ns,
      f'(expected log 2/(2 log 3) = {np.log(2) / (2 * np.log(3)):.3f})')
table('E3  rank 1, mu = nu = Cantor measure: no X', c, c, ns,
      f'(expected 2 - 2 log 2/log 3 = {2 - 2 * np.log(2) / np.log(3):.3f})')

print('E4  rank 1, delta_1 and lacunary atoms: no X, but bounded along the powers of 2')
k = np.arange(1, 61)
w = np.exp(2j * np.pi / 2.0 ** k)
mass = 4 * np.sin(np.pi / 2.0 ** k) ** 2
cl = np.array([np.sum(mass * w ** q) for q in range(1024)])
one = np.ones(1024, complex)


def closed(n):                    # sum_k |1 - w_k^n|^2 with exact reduction of n mod 2^k
    return sum(4 * np.sin(np.pi * ((n % 2 ** int(q)) / 2.0 ** int(q))) ** 2 for q in k)


print('   check of the closed form sum_k |1-w_k^n|^2 against rho, n <= 300: error',
      f'{max(abs(rho(one, cl, n) - closed(n)) for n in range(1, 301)):.1e}')
print('   n = 2^j:        ', '  '.join(f'{closed(2 ** j):.4f}' for j in range(1, 41, 6)))
print('   n = (4^j - 1)/3:', '  '.join(f'{closed((4 ** j - 1) // 3):.4f}' for j in range(1, 21, 3)))


def mom2(entry):                  # moments of the 2x2 density ((1, e zbar), (conj(e) z, 1)) dmu
    q = np.arange(PMAX - 1)
    cm1 = np.concatenate([[np.conj(c[1])], c[:PMAX - 2]])
    M = np.zeros((PMAX - 1, 2, 2), complex)
    M[:, 0, 0] = M[:, 1, 1] = c[q]
    M[:, 0, 1] = entry * cm1
    M[:, 1, 0] = np.conj(entry) * c[q + 1]
    return M


ns2 = [1, 4, 16, 64, 256, 1024, 2048]
MA = mom2(1.0)
table('E5  rank 2, X = V on L^2(mu)', MA, 4 * mom2(-1.0), ns2)
print('   maximum over all n <= 100:', f'{max(rho(MA, 4 * mom2(-1.0), n) for n in range(1, 101)):.6f}', '(<= 4)')
table('E6  rank 2, the sign changed: no X', MA, 4 * mom2(1.0), ns2,
      f'(expected {2 - 2 * np.log(2) / np.log(3):.3f})')

ang = np.array([0.0, 2 * np.pi / 3, 4 * np.pi / 3])
vec = np.sqrt(2 / 3) * np.stack([np.cos(ang / 2 + 0.2), np.exp(1j * ang) * np.sin(ang / 2 + 0.2)], axis=1)
W0 = sum(np.outer(v, v.conj()) for v in vec)
Wi = np.linalg.inv(np.linalg.cholesky(W0))
vec = vec @ Wi.T                  # sum v v* = I
q = np.arange(P1 // 2)
scal = [cantor_char(q), np.exp(0.4j * q) * cantor_char(q), np.exp(0.9j * q)]
SIG = sum(np.multiply.outer(s, np.outer(v, v.conj())) for s, v in zip(scal, vec))
assert np.allclose(SIG[0], np.eye(2))
DS = 4 * dual(SIG)
print('E7: smallest eigenvalue of T_256(Sigma\'):', f'{eigh(bt(DS, 256), eigvals_only=True)[0]:.2e}')
table('E7  rank 2, X = I, two overlapping Cantor measures and an atom', SIG, DS, ns2)
print('   maximum over all n <= 100:', f'{max(rho(SIG, DS, n) for n in range(1, 101)):.6f}', '(<= 4)')
table('    the same Sigma against itself: no X', SIG, SIG, ns2)

H = digamma(np.maximum(p, 1) + 1.0) + np.euler_gamma     # harmonic numbers
pp = np.maximum(p, 1)
f1 = np.where(p == 0, 0.0, -0.5 / pp)                    # log|1-z|
f2 = np.where(p == 0, np.pi ** 2 / 12, (2 * H - 1.0 / pp) / (2 * pp))   # (log|1-z|)^2


def power_coeff(b):               # Fourier coefficients of |1-z|^{2b}
    x = 1 + b - p
    return ((-1.0) ** p * gammasgn(x) * np.exp(gammaln(1 + 2 * b) - gammaln(1 + b + p) - gammaln(x)))


def pair(phi, phi2):
    A = np.zeros((PMAX, 2, 2), complex)
    B = np.zeros((PMAX, 2, 2), complex)
    A[:, 0, 0] = B[:, 1, 1] = phi2
    A[0, 1, 1] = B[0, 0, 0] = 1
    A[:, 0, 1] = A[:, 1, 0] = phi
    B[:, 0, 1] = B[:, 1, 0] = -phi
    return A, B


A, B = pair(f1, f2)
table('E8a rank 2, phi = log|1-z| in BMO: X exists', A, B, ns2 + [4096, 8192])
leb = np.zeros(PMAX, complex)
leb[0] = 1
table('    one of the two rank-one pieces of E8a alone, (., phi zbar)1: no X (phi unbounded)', f2.astype(complex), leb, ns)
A, B = pair(power_coeff(-1 / 8), power_coeff(-1 / 4))
table('E8b rank 2, phi = |1-z|^{-1/4} not in BMO: no X', A, B, ns2 + [4096, 8192], '(expected 0.5)')
