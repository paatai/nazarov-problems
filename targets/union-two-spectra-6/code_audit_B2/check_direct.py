# Curated by Paata Ivanisvili
# Test of (A): s_k <= (pi/(2 m^2)) (eps^{1/2} + ((R_A+R_B)/N)^{1/2}) for ALL disjoint A in Z_{R_A}, B in Z_{R_B}, all k, mu(E)>=m,
# eps = int_E rho-density; and of (C): m <= eps + 2(R/N)^{1/2} + 2||g||. E = set of measure m where the density is smallest (worst case).
import numpy as np, random
from collections import defaultdict
from check_prop6 import Rmax, orthonormal, randB3
random.seed(21); rng = np.random.default_rng(21)
M = 2 ** 14; x = np.arange(M) / M
def one(A, B, G):
    L = A + B; N = len(G); RA, RB = max(1, Rmax(A)), max(1, Rmax(B)); R = max(RA, RB)
    rho = G.T @ G.conj() / N; d = np.real(np.diag(rho)); nA = len(A); Bi = {b: i + nA for i, b in enumerate(B)}
    F = np.exp(2j * np.pi * np.outer(x, np.array(L))) @ G.T                 # values of gamma_l
    dens = np.mean(np.abs(F) ** 2, axis=1); g = np.mean((np.exp(2j*np.pi*np.outer(x, A)) @ G[:, :nA].T) * np.conj(np.exp(2j*np.pi*np.outer(x, B)) @ G[:, nA:].T), axis=1)
    s = defaultdict(float)
    for i, a in enumerate(A):
        for b in B: s[a - b] += d[i]
    smax = max(s.values()); srt = np.sort(dens); out = 0; outC = -9
    for m in (0.05, 0.1, 0.25, 0.5, 0.75, 1.0):
        eps = np.sum(srt[:int(m * M)]) / M
        out = max(out, smax / (np.pi / (2 * m * m) * (eps ** .5 + ((RA + RB) / N) ** .5)))
        outC = max(outC, m - (eps + 2 * (R / N) ** .5 + 2 * np.sqrt(np.mean(np.abs(g) ** 2))))
    return out, outC
w = 0; wC = -9
for t in range(150):
    n = random.randint(5, 40)
    A = sorted({int(1.35 ** (i + 6)) * random.choice([1, 1, -1]) + random.randint(0, 3) for i in range(n)}) if t % 2 else randB3(min(n, 12), 1500)
    A = [a for a in A if abs(a) < M // 4]
    r = random.randint(1, 30); B = [a + r for a in A] if t % 3 else [a + random.choice([r, -r, 2 * r]) for a in A]
    B = sorted(set(B) - set(A)); L = A + B; rows = []
    for i, a in enumerate(A):
        for q in (r, -r, 2 * r):
            if a + q in B:
                j = len(A) + B.index(a + q)
                if all(abs(v[j]) < 1e-12 for v in rows):
                    v = np.zeros(len(L), complex); v[i] = 1; v[j] = -1; rows.append(v / np.sqrt(2)); break
    if not rows: continue
    G = np.array(rows) if t % 5 else orthonormal(rng.normal(size=(max(1, len(L) // 2), len(L))) + 0j)
    a, c = one(A, B, G); w = max(w, a); wC = max(wC, c)
print("(A): largest quotient s_k/bound =", round(w, 4), " (must be <= 1);  (C): max of m - right side =", round(wC, 4), " (must be <= 0)")
# sharp lower bound int_E |s+w e_k| >= (2/pi) m^2 s : minimise over |w| on the best E
best = 9
for m in np.linspace(0.02, 1, 50):
    for u in np.linspace(0, 2, 81):
        v = np.sort(np.abs(1 + u * np.exp(2j * np.pi * x))); best = min(best, np.sum(v[:int(round(m * M))]) / M / (2 / np.pi * m * m))
print("min of int_E|s+w e_k| / ((2/pi) m^2 s) =", round(best, 3), "(must be >= 1)")
