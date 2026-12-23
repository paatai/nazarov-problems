# Curated by Paata Ivanisvili
"""Independent numerical checks of Sections 11 and 12 of main_v4.tex (evidence only).

psi = exp(l (H[chi_F] - nu)), l = log(1/rho); Taylor coefficients from those of H[chi_F] by the exponential recursion.
(1) (11.2); exact value mu_J (Gram determinants of C_0..) against the product (11.3), and Theorem H;
(2) (12.1): least norm of w, and the supremum over y as a generalized eigenvalue;
(3) optional improvement: the head k_j = floor((3/2)^j) with three factors: product <= (1+l) rho^{-3(1-nu)}.
"""
import numpy as np
from scipy.linalg import eigh
rng = np.random.default_rng(7)


def psi_hat(arcs, l, K):
    """arcs: list of (start, length) in R/Z, disjoint; returns nu and psi^(0..K)"""
    k = np.arange(1, K + 1)
    c = np.zeros(K, complex)
    for s, d in arcs:                         # int_F conj(zeta)^k
        c += (np.exp(-2j * np.pi * k * s) - np.exp(-2j * np.pi * k * (s + d))) / (2j * np.pi * k)
    nu = sum(d for _, d in arcs)
    g = 2 * l * c                             # exponent = sum_{k>=1} g_k z^k
    p = np.zeros(K + 1, complex); p[0] = 1
    kg = k * g
    for n in range(1, K + 1):
        p[n] = np.dot(kg[:n], p[n - 1::-1][:n]) / n
    return nu, p


def random_set(nu, m):
    gaps = rng.dirichlet(np.ones(m)) * (1 - nu); lens = rng.dirichlet(np.ones(m)) * nu
    s = 0; arcs = []
    for g, d in zip(gaps, lens):
        s += g; arcs.append((s, d)); s += d
    return arcs


def R(eta):
    r = 1
    while eta ** r >= 1 - eta:
        r += 1
    return r


def mu(p, J):
    J = [0] + list(J); K = max(J)
    C = np.zeros((len(J), K + 1), complex)
    for a, j in enumerate(J):
        C[a, :j + 1] = np.conj(p[:j + 1][::-1])
    # reciprocal of the distance of C_0 from span C_j, by QR for stability
    Q, _ = np.linalg.qr(C[1:].T)
    v = C[0] - Q @ (Q.conj().T @ C[0]); v = v - Q @ (Q.conj().T @ v)
    return 1 / np.linalg.norm(v)


worst = 0; worstH = 0; cnt = 0
for _ in range(150):
    nu = rng.uniform(.55, .97); l = rng.uniform(.5, 9); m = rng.integers(1, 6)
    eta = rng.uniform(.3, .8); L = int(rng.choice([0, 0, 1, 2, 5]))
    k = [int(np.ceil(max(L, 1) / eta + rng.integers(0, 4)))] if L else [int(rng.integers(1, 4))]
    if L and k[0] <= L: k[0] = L + 1
    while k[-1] < 220 and len(k) < 14:
        k.append(int(np.ceil(k[-1] / eta)) + int(rng.integers(0, 2)))
    nu, p = psi_hat(random_set(nu, m), l, k[-1])
    G2 = np.cumsum(np.abs(p) ** 2); G = lambda x: np.sqrt(G2[x])
    assert G(k[-1]) <= np.exp((1 - nu) * l) * (1 + 1e-9)
    prod = 1.0 if L == 0 else 2 ** L * np.exp(2 * (1 - nu) * l)
    prev = L
    for x in k:
        prod *= G(x) / G(x - prev - 1); prev = x
    M = mu(p, list(range(1, L + 1)) + k)
    worst = max(worst, M / prod)
    r = R(eta); bound = np.exp(r * (1 - nu) * l) * (1 if L == 0 else 2 ** L * np.exp(2 * (1 - nu) * l))
    worstH = max(worstH, M / bound); cnt += 1
print('(1)', cnt, 'models: max mu_J/product (11.3) = %.4f, max mu_J/(bound of Prop. 11.4) = %.4f (both must be <= 1)' % (worst, worstH))

w2 = 0; eq = 0
for _ in range(60):
    nu = rng.uniform(.5, .95); l = rng.uniform(.5, 7); vk = int(rng.integers(0, 12)); A = vk + int(rng.integers(0, 40)); s = int(rng.integers(1, 9))
    nu, p = psi_hat(random_set(nu, 3), l, A + s)
    v = rng.normal(size=vk + 1) + 1j * rng.normal(size=vk + 1); v /= v[0]
    col = lambda m: np.array([p[A + j - m] if A + j - m >= 0 else 0 for j in range(1, s + 1)])
    T = np.array([col(m) for m in range(vk + 1, A + s + 1)]).T            # w -> (psi w)^(A+j)
    b = -sum(v[m] * col(m) for m in range(vk + 1))
    w = np.linalg.pinv(T, rcond=1e-14) @ b
    assert np.abs(T @ w - b).max() < 1e-7 * (1 + np.abs(b).max())
    full = np.array([col(m) for m in range(0, A + s + 1)]).T
    N1 = full @ full.conj().T; N2 = T @ T.conj().T                         # Gamma_y(A+s)^2, Gamma_y(A+s-vk-1)^2 as forms in y
    lam = eigh(N1, N2, eigvals_only=True)[-1]
    lhs = np.sqrt(np.linalg.norm(v) ** 2 + np.linalg.norm(w) ** 2); rhs = np.linalg.norm(v) * np.sqrt(lam)
    w2 = max(w2, lhs / rhs)
print('(2) 60 models: max of the two sides of (12.1), left/right = %.4f (must be <= 1)' % w2)

seq = [3 ** j // 2 ** j for j in range(1, 400)]
assert all(seq[i] - seq[i - 1] - 1 >= seq[i - 3] for i in range(5, 399)), 'p_i >= k_{i-3} for i >= 6'
w3 = 0
for _ in range(60):
    nu = rng.uniform(.6, .97); l = rng.uniform(.3, 10); n = int(rng.integers(3, 17))
    k = seq[:n]
    nu, p = psi_hat(random_set(nu, int(rng.integers(1, 5))), l, k[-1])
    G2 = np.cumsum(np.abs(p) ** 2); G = lambda x: np.sqrt(G2[x])
    prod = 1; prev = 0
    for x in k:
        prod *= G(x) / G(x - prev - 1); prev = x
    assert G(2) / G(1) <= 1 + l
    w3 = max(w3, prod / ((1 + l) * np.exp(3 * (1 - nu) * l)))
print('(3) floor((3/2)^j): p_i >= k_{i-3} for 6 <= i <= 399; 60 models: max product/((1+l) rho^{-3(1-nu)}) = %.4f (must be <= 1)' % w3)
