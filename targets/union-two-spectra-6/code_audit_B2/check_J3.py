# Curated by Paata Ivanisvili
# J=3: Lambda = L1 u L2 u L3, L1,L2 B_3-sets, L3 in Z_R. Checks (i) diagonal parts: norm^2 of g_jj without mean <= R/N;
# (ii) the estimate of the density outside S u {0}; (iii) that S must contain -S^{ij} (count of cases where it matters).
import numpy as np, random
from collections import defaultdict
from check_prop6 import randB3, Rmax, orthonormal
random.seed(5); rng = np.random.default_rng(5)
wd = wt = 0; need = 0; runs = 0
for t in range(300):
    L1 = randB3(random.randint(3, 8), 5000); r1, r2 = random.randint(1, 30), random.randint(31, 60)
    L2 = [a + r1 for a in L1 if a + r1 not in L1]; L3 = [a - r2 for a in L1] + [random.randint(-6000, 6000) for _ in range(4)]
    L2 = [b for b in L2 if b not in L1]; L3 = sorted(set(L3) - set(L1) - set(L2)); P = [L1, L2, L3]; J = 3
    L = L1 + L2 + L3; n = len(L); lab = [0] * len(L1) + [1] * len(L2) + [2] * len(L3); R = max(1, Rmax(L1), Rmax(L2), Rmax(L3))
    rows = []
    for a in L1:                                              # gamma supported on a, a+r1, a-r2 (small clusters), orthogonal to each other
        J3 = [L.index(x) for x in (a, a + r1, a - r2) if x in L]
        v = np.zeros(n, complex); z = rng.normal(size=len(J3)) + 1j * rng.normal(size=len(J3)); v[J3] = z / np.linalg.norm(z); rows.append(v)
    G = np.array(rows)
    if np.linalg.norm(G @ G.conj().T - np.eye(len(G))) > 1e-9 or t % 4 == 0: G = orthonormal(rng.normal(size=(max(1, n // 2), n)) + 0j)
    N = len(G); rho = G.T @ G.conj() / N; d = np.real(np.diag(rho)); runs += 1
    dens = defaultdict(complex); diag = [defaultdict(complex) for _ in range(3)]; s = [[defaultdict(float) for _ in range(3)] for _ in range(3)]
    for i in range(n):
        for j in range(n):
            k = L[i] - L[j]; dens[k] += rho[i, j]
            if lab[i] == lab[j]: diag[lab[i]][k] += rho[i, j]
            else: s[lab[i]][lab[j]][k] += d[i]
    assert abs(dens[0] - 1) < 1e-9
    for j in range(3): wd = max(wd, sum(abs(v) ** 2 for k, v in diag[j].items() if k) / (R / N))
    for tau in (0.5, 0.2, 0.05, 0.01):
        S0 = {k for i in range(3) for j in range(i + 1, 3) for k, v in s[i][j].items() if v >= tau}; S = S0 | {-k for k in S0}
        lhs = np.sqrt(sum(abs(v) ** 2 for k, v in dens.items() if k and k not in S)); one = np.sqrt(sum(abs(v) ** 2 for k, v in dens.items() if k and k not in S0))
        rhs = J * (R / N) ** .5 + J * (J - 1) * ((R * (tau + 2 * N ** -.5)) ** (1 / 3) + 1 / N) ** .5
        wt = max(wt, lhs / rhs); need += one > lhs + 1e-9
print("runs %d: (i) max %.3f (<=1); (ii) max quotient %.3f (<=1); (iii) cases where -S^{ij} matters: %d" % (runs, wd, wt, need))
