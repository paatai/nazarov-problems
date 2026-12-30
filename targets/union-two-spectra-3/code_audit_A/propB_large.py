# Curated by Paata Ivanisvili
# Hostile audit A of N132: Proposition B for the primes to which the text applies it (p >= 70 for (a), p >= 172 for (b)).
# Part 1 (integers, 64 bit, |psi| < 2^62 is asserted): R(L1) = R(L2) = 1.  Because the intervals N_l-N_m+[-L,L] are pairwise
#   disjoint and disjoint from [-2L,2L] (checked in propB_exact.py), R <= 1 is equivalent to:
#   (i) all differences psi(v-v'), v != v' in the same block, are different, over all blocks together;
#   (ii) for l != m the p^2 (resp. (p-1)^2) numbers psi(v)-psi(v'), v in block l, v' in block m, are different.
# Part 2 (floating point, relative errors about 1e-15, compared with margins of several per cent):
#   phi^(k) = (W_T^(k)+W_T^(-k))/4, all entries of all p-1 blocks, their minimum, the bound 1/(16p), the top singular values.
# usage: python3 propB_large.py p
import sys
import numpy as np

p = int(sys.argv[1])
T = p * p; Q = 10 * T
L = 2 * T * (1 + Q + Q * Q)
assert L < 2 ** 62
s = np.arange(p, dtype=np.int64)
lam = np.arange(1, p, dtype=np.int64)
V = np.stack([np.broadcast_to(s, (p - 1, p)), lam[:, None] * s % p, lam[:, None] * (s * s % p) % p], axis=2)
t = s[1:]
U = np.stack([np.broadcast_to((-t) % p, (p - 1, p - 1)), lam[:, None] * t % p, lam[:, None] * (t * t % p) % p], axis=2)
psi = lambda z: z[..., 0] + Q * z[..., 1] + Q * Q * z[..., 2]
print("Curated by Paata Ivanisvili\np =", p)
for name, S in (("L1", psi(V)), ("L2", psi(U))):
    n = S.shape[1]
    off = ~np.eye(n, dtype=bool)
    inner = np.concatenate([(S[i][:, None] - S[i][None, :])[off] for i in range(p - 1)])
    ok1 = len(np.unique(inner)) == len(inner) and not (inner == 0).any()
    ok2 = True
    for i in range(p - 1):
        for j in range(p - 1):
            if i != j:
                d = np.sort((S[i][:, None] - S[j][None, :]).ravel())
                if (d[1:] == d[:-1]).any():
                    ok2 = False
    print(" R(%s) <= 1:  same block %s (%d differences), different blocks %s" % (name, ok1, len(inner), ok2))

# part 2
def What(k):
    """Fourier coefficient of W_T at k (array (...,3)), all |k_j| < p"""
    kk = k % p
    hat = np.where((kk[..., 2] + kk[..., 0] * kk[..., 1]) % p == 0, 1.0 / p, 0.0) - 1.0 / p ** 2
    x = np.pi * k / (2.0 * p)
    snc = np.where(k == 0, 1.0, np.sin(x) / np.where(k == 0, 1.0, x))
    return hat * np.prod(0.5 * snc * (1 - np.abs(k) / T), axis=-1)

mn, mx, count = np.inf, 0.0, 0
tops = []
for i in range(p - 1):
    k = U[i][:, None, :] - V[i][None, :, :]
    A = 0.25 * (What(k) + What(-k))
    assert (np.abs(k) < p).all()
    mn = min(mn, A.min()); mx = max(mx, A.max())
    sv = np.linalg.svd(A, compute_uv=False)
    tops.append(sv[0]); count += int((sv >= 1 / 140).sum())
print(" min entry * 130p = %.6f (claim >= 1 for p >= 172)   max entry * 16p = %.6f (claim <= 1)" % (mn * 130 * p, mx * 16 * p))
print(" top singular value of the blocks: min %.6f max %.6f   1/140 = %.6f   number of singular values >= 1/140: %d  (claim >= p-1 = %d)"
      % (min(tops), max(tops), 1 / 140, count, p - 1))
