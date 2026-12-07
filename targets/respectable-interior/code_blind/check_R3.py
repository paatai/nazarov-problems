"""Numerical sanity checks for R3 (evidence only).

(a) min ||A - E|| over A in M_{m,n} with s_1(A) = s_2(A), where E = e^{i theta} e_1 e_1^* (rank one, norm 1):
    the proof says the minimum is exactly 1/2 (attained at A = diag(e^{i theta}/2, e^{i psi}/2, 0...)).
(b) the matrix lemma: if rank B >= 2 and s_1(A) > s_2(A) then |tr(AB)| < ||A|| ||B||_{S_1}; we check that the
    ratio |tr(AB)| / (||A|| ||B||_1) stays <= 1 - (1 - s2/s1) * sigma_2(B)/||B||_1 (the explicit bound from the proof).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import expm

rng = np.random.default_rng(7)


def unitary_from_params(x, k):
    H = np.zeros((k, k), dtype=complex)
    iu = np.triu_indices(k, 1)
    nh = len(iu[0])
    H[iu] = x[:nh] + 1j * x[nh:2 * nh]
    H = H - H.conj().T
    H[np.diag_indices(k)] = 1j * x[2 * nh:2 * nh + k]
    return expm(H)


def nparams(k):
    return k * (k - 1) + k


def build_A(x, m, n):
    km = nparams(m)
    kn = nparams(n)
    Um = unitary_from_params(x[:km], m)
    Vn = unitary_from_params(x[km:km + kn], n)
    s = abs(x[km + kn])
    rest = x[km + kn + 1:]
    r = min(m, n)
    sig = np.zeros(r)
    sig[0] = sig[1] = s
    if r > 2:
        sig[2:] = s / (1 + np.exp(-rest[: r - 2]))  # in (0, s)
    D = np.zeros((m, n), dtype=complex)
    D[np.arange(r), np.arange(r)] = sig
    return Um @ D @ Vn.conj().T


def obj(x, m, n, E):
    return np.linalg.norm(build_A(x, m, n) - E, 2)


print("(a) min ||A - E|| subject to s1(A) = s2(A)")
for (m, n) in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 3), (4, 4)]:
    theta = rng.uniform(0, 2 * np.pi)
    E = np.zeros((m, n), dtype=complex)
    E[0, 0] = np.exp(1j * theta)
    dim = nparams(m) + nparams(n) + 1 + max(0, min(m, n) - 2)
    best = np.inf
    for trial in range(40):
        x0 = rng.normal(size=dim)
        res = minimize(obj, x0, args=(m, n, E), method="Nelder-Mead", options={"maxiter": 20000, "xatol": 1e-10, "fatol": 1e-12})
        res = minimize(obj, res.x, args=(m, n, E), method="Powell", options={"maxiter": 20000, "xtol": 1e-10, "ftol": 1e-13})
        best = min(best, res.fun)
    # random sampling lower envelope
    samp = min(obj(rng.normal(size=dim) * rng.uniform(0.1, 3), m, n, E) for _ in range(20000))
    A_star = np.zeros((m, n), dtype=complex)
    A_star[0, 0] = np.exp(1j * theta) / 2
    A_star[1, 1] = 0.5
    print(f"  {m}x{n}: optimizer min = {best:.10f}, random-sample min = {samp:.6f}, value at A*=diag(E11/2, 1/2) = {np.linalg.norm(A_star - E, 2):.10f}")

print("(b) matrix lemma, explicit gap")
worst = -np.inf
for _ in range(200000):
    m, n = rng.integers(2, 5), rng.integers(2, 5)
    A = rng.normal(size=(m, n)) + 1j * rng.normal(size=(m, n))
    B = rng.normal(size=(n, m)) + 1j * rng.normal(size=(n, m))
    sA = np.linalg.svd(A, compute_uv=False)
    sB = np.linalg.svd(B, compute_uv=False)
    ratio = abs(np.trace(A @ B)) / (sA[0] * sB.sum())
    bound = 1 - (1 - sA[1] / sA[0]) * sB[1] / sB.sum()
    worst = max(worst, ratio - bound)
print(f"  max over 2e5 random pairs of [ratio - bound] = {worst:.3e} (should be <= 0)")
