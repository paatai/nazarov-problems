"""Blind reconstruction A, zygmund-union-2: numerical sanity checks of Propositions 3 and 4 (not used in proofs)."""
import numpy as np

rng = np.random.default_rng(0)

# ---------- Proposition 3: J = 3, Gamma = 3 * {1, 2, 4, 8, ...} (lacunary, R = 1) on a fine grid ----------
J = 3
M = 3 * 2**12                      # grid points; x = k/M, multiple of J so that floor(Jx) is exact
x = np.arange(M) / M
Gam = J * np.array([2**k for k in range(8)])       # R(Gamma) = 1 (distinct differences)
def sigma(j):
    return np.exp(2j * np.pi * j * np.floor(J * x) / J)
def rand_g():
    c = rng.normal(size=len(Gam)) + 1j * rng.normal(size=len(Gam))
    return (c[None, :] * np.exp(2j * np.pi * np.outer(x, Gam))).sum(1)
ip = lambda u, v: np.mean(u * np.conj(v))
g1, g2 = rand_g(), rand_g()
print('(a) max |<sigma_j g1, sigma_k g2>| for j != k:',
      max(abs(ip(sigma(j) * g1, sigma(k) * g2)) for j in range(1, J + 1) for k in range(1, J + 1) if j != k))
u = sum(sigma(j) for j in range(1, J + 1)) * g1
print('(c) max |u| on [1/J,1):', np.abs(u[x >= 1 / J]).max(), ' ||u||^2 =', np.mean(abs(u)**2), ' J||g||^2 =', J * np.mean(abs(g1)**2))

# (b): Hilbert-Schmidt bound sum_{l != l'} |1_E^(l - l')|^2 <= R mu(E)(1 - mu(E)) for a random set E
E = (rng.random(M) < 0.37)
Ehat = lambda r: np.mean(E * np.exp(-2j * np.pi * r * x))
hs = sum(abs(Ehat(a - b))**2 for a in Gam for b in Gam if a != b)
print('(b) HS^2 =', hs, '<= R mu(1-mu) =', E.mean() * (1 - E.mean()))

# ---------- Proposition 4: lambda_4 of a union of two R=1 sets in {0,...,n-1}^r is <= (4(1+R))^(1/4) ----------
def l4_ratio(F, c, n, r, samples=200000):
    z = np.exp(2j * np.pi * rng.random((samples, r)))
    f = (c[None, :] * np.prod(z[:, None, :] ** F[None, :, :], axis=2)).sum(1)
    return np.mean(abs(f)**4)**0.25 / np.sqrt(np.sum(abs(c)**2))
n, r = 3, 6
L1 = np.array([[0] * 6, [1, 1, 1, 0, 0, 0], [0, 0, 0, 2, 2, 2]])
L2 = np.array([[2, 2, 0, 1, 0, 1], [1, 0, 2, 0, 2, 1]])
F = np.vstack([L1, L2])
def Rcount(S):
    from collections import Counter
    d = Counter(tuple(a - b) for a in S for b in S if tuple(a) != tuple(b))
    return max(d.values())
print('R(L1), R(L2), R(F) =', Rcount(L1), Rcount(L2), Rcount(F))
worst = max(l4_ratio(F, rng.normal(size=len(F)) + 1j * rng.normal(size=len(F)), n, r, 40000) for _ in range(20))
print('Prop 4: max sampled ||f||_4/||c||_2 =', worst, ' bound (4(1+R))^(1/4) =', (4 * 2) ** 0.25)
