# Curated by Paata Ivanisvili
# Hostile audit A of N132: direct tests of Theorem 1.
# (A) E = {t : Kt in F}: the smallest eigenvalue of T_E on Lambda is the minimum over the residue classes r mod K of the smallest eigenvalue
#     of T_F on (Lambda cap (r+KZ) - r)/K  (exact formula used in the audit).
# (B) M(k) <= R for all k < 0 (D = 0), huge multiplicity for k > 0: pairs L1 = L2+T, L1 = union of right translates of pieces of L2,
#     separated B2 pairs.  E is chosen by an adversary against the N lowest eigenfunctions.  Checked:
#     (B1) Jensen: log(1/2) <= int log|1/2 + g - g^-|;
#     (B2) the explicit form of the case D = 0 derived in the audit: eps + 4R/N >= m * 14.5^(-1/m), eps = mean of the N lowest eigenvalues.
import numpy as np
from collections import Counter
from check_tools import R, random_set, chi_hat
rng = np.random.default_rng(11)
print("Curated by Paata Ivanisvili")

# (A)
worst = 0
for _ in range(60):
    lam = np.array(sorted(random_set(12, 150, 2)))
    lam = np.array(sorted(set(lam) | set(lam + int(rng.integers(1, 9)))))
    n, K = 256, int(rng.integers(2, 8))
    F = (rng.random(n) < rng.uniform(0.2, 0.7)).astype(float)
    # chi_E^(k) = chi_F^(k/K) if K | k, else 0
    diff = lam[:, None] - lam[None, :]
    TE = np.where(diff % K == 0, chi_hat(F, n, diff // K), 0)
    lo = np.linalg.eigvalsh(TE)[0]
    # independent computation of T_E on a fine grid that contains the K-periodic set exactly
    g = n * K; E = np.tile(F, K)
    lo2 = np.linalg.eigvalsh(chi_hat(E, g, diff))[0]
    cl = min(np.linalg.eigvalsh(chi_hat(F, n, d[:, None] - d[None, :]))[0] for d in
             [(lam[lam % K == r] - r) // K for r in range(K) if (lam % K == r).any()])
    worst = max(worst, abs(lo - cl), abs(lo - lo2))
print("(A) largest deviation from the formula for E = {Kt in F}:", worst)

# (B)
res = Counter(); marg1 = marg2 = np.inf; mineps = {}
for trial in range(240):
    kind = trial % 4; L = 200; sz = int(rng.integers(8, 14))
    A = random_set(sz, L, 1)
    if kind == 0: L2, L1 = A, [a + 2 * L + 1 for a in A]                       # M(2L+1) = |A|
    elif kind == 1: L2 = A; L1 = [b + 2 * L + 1 for b in random_set(sz, L, 1)]  # separated, generic
    elif kind == 2:                                                             # several positive translation lengths
        ts = [3, 11, 41, 155]; L2 = A; L1 = [a + ts[i % 4] for i, a in enumerate(A)]
    else: L2, L1 = [-a - L for a in A], [a + L for a in A]                       # L1 in N, L2 = -L1
    L1 = [a for a in dict.fromkeys(L1) if a not in L2]
    M = Counter(a - b for a in L1 for b in L2)
    Rr = max(1, R(L1), R(L2), max([v for k, v in M.items() if k < 0], default=0))
    lam = np.array(L1 + L2); d1 = len(L1); d = len(lam); diff = lam[:, None] - lam[None, :]
    n = 1024; m = [0.2, 0.3, 0.4, 0.5][trial // 4 % 4]; Mn = int(round(m * n)); mu = Mn / n
    N = int(rng.integers(max(Rr, 2), d // 2 + 1))
    E = np.zeros(n); E[rng.permutation(n)[:Mn]] = 1
    if trial % 8 < 4: E = np.zeros(n); E[(np.arange(Mn) + rng.integers(n)) % n] = 1
    x = (np.arange(n) + .5) / n; ex = np.exp(2j * np.pi * np.outer(x, lam))
    for it in range(8):
        w, Y = np.linalg.eigh(chi_hat(E, n, diff)); G = Y[:, :N]
        if it < 7:
            F = (np.abs(ex @ G) ** 2).mean(axis=1); E = np.zeros(n); E[np.argsort(F, kind="stable")[:Mn]] = 1
    eps = w[:N].mean(); rho = G @ G.conj().T / N
    NY = 131072; y = np.arange(NY) / NY; H = np.full(NY, 0.5 + 0j)
    gh = {}
    for i in range(d1):
        for j in range(d1, d):
            k = lam[i] - lam[j]; gh[k] = gh.get(k, 0) + rho[i, j]
    for k, v in gh.items():
        if not (k < 0 and M[k] <= Rr): H += v * np.exp(2j * np.pi * k * y)
    j1 = np.log(np.abs(H)).mean() - np.log(.5)
    if j1 < 1e-3:                       # doubtful at this resolution: refine the quadrature near the zeros of H
        for NZ in (2 ** 20, 2 ** 23):
            y = np.arange(NZ) / NZ; H = np.full(NZ, 0.5 + 0j)
            ks = np.array([k for k in gh if not (k < 0 and M[k] <= Rr)]); vs = np.array([gh[k] for k in ks])
            sp = np.zeros(NZ, complex); sp[ks % NZ] = vs; sp[0] += .5
            H = np.fft.ifft(sp) * NZ; j1 = np.log(np.abs(H)).mean() - np.log(.5)
    marg1 = min(marg1, j1); res["B1 violated"] += int(j1 < -1e-5)
    b2 = eps + 4 * Rr / N - mu * 14.5 ** (-1 / mu); marg2 = min(marg2, b2); res["B2 violated"] += int(b2 < 0)
    res["max M(k), k>0: %d" % max(M.values())] += 1
    if kind != 1: mineps[(kind, m)] = min(mineps.get((kind, m), 9), eps)
print("(B) ", dict(res)); print("    smallest margins: B1 %.6f  B2 %.4f" % (marg1, marg2))
print("    smallest mean of the N lowest eigenvalues, against beta(m) = m - sin(pi m)/pi:")
for (k, m), v in sorted(mineps.items()):
    print("      kind %d m = %.1f : %.4f   beta(m) = %.4f" % (k, m, v, m - np.sin(np.pi * m) / np.pi))
