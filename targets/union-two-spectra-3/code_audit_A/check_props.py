# Curated by Paata Ivanisvili
# Hostile audit A of N132: (F1)-(F3), Propositions 3, 4, D tested as inequalities on many configurations
# (random pairs, translated pairs, separated pairs; E random, periodic, or adversarial = where the low functions are small).
# E is a union of cells [j/n,(j+1)/n); all integrals over E are exact (Fourier coefficients of the cells). Also Prop. C, example.
import numpy as np
from collections import Counter
rng = np.random.default_rng(7)

def R(S):
    c = Counter(a - b for a in S for b in S if a != b)
    return max(c.values()) if c else 0

def random_set(size, L, Rmax):
    S = []
    for _ in range(4000):
        if len(S) == size: break
        x = int(rng.integers(-L, L))
        if x not in S and R(S + [x]) <= Rmax:
            S.append(x)
    return S

def chi_hat(E, n, ks):
    e = np.fft.fft(E) / n
    cell = np.where(ks == 0, 1.0, (1 - np.exp(-2j * np.pi * ks / n)) / np.where(ks == 0, 1, 2j * np.pi * ks / n))
    return e[ks % n] * cell

viol = Counter(); tests = Counter(); tight = {"P3": np.inf, "P3sharp": np.inf, "P4": np.inf, "D": np.inf, "F1": np.inf}
def check(name, lhs, rhs, tol=1e-9):
    tests[name] += 1
    if lhs > rhs + tol: viol[name] += 1
    if name in tight: tight[name] = min(tight[name], rhs - lhs)

import sys
for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
    kind = trial % 4
    sz = int(rng.integers(5, 14)); Lm = int(rng.integers(120, 240)); r0 = int(rng.integers(1, 3))
    A = random_set(sz, Lm, r0)
    if kind == 0: B = random_set(sz, Lm, r0)
    elif kind == 1: B = [a + 1 + int(rng.integers(0, 5)) for a in A]
    elif kind == 2: B = [a - 2 * Lm - 3 for a in random_set(sz, Lm, r0)]
    else: B = [a + int(rng.integers(1, 3)) * 7 for a in A]
    B = [b for b in dict.fromkeys(B) if b not in A]
    Rr = max(R(A), R(B), 1)
    lam = np.array(A + B); nA = len(A); d = len(lam)
    n = 512; m = rng.uniform(0.1, 0.5); M = int(m * n); mu = M / n
    diff = lam[:, None] - lam[None, :]                      # <e_l, e_k>_E = chi_hat(k-l)
    s = rng.random(n) if trial % 3 else np.tile(rng.random(16), n // 16) + 1e-6 * rng.random(n)
    E = np.zeros(n); E[np.argsort(s)[:M]] = 1
    N = max(Rr, int(rng.integers(1, max(2, d // 2))))
    if N > d: continue
    for it in range(6):                                     # adversary: E := where the N lowest eigenfunctions are small
        TE = chi_hat(E, n, diff)
        w, Y = np.linalg.eigh(TE)
        G = Y[:, :N]
        x = (np.arange(n) + 0.5) / n
        F = (np.abs(np.exp(2j * np.pi * np.outer(x, lam)) @ G) ** 2).mean(axis=1)
        if it < 5: E = np.zeros(n); E[np.argsort(F)[:M]] = 1
    eps = w[:N].mean()
    rho = G @ G.conj().T / N                                # rho(a,b) = N^{-1} sum gamma^(a) conj gamma^(b)
    # Fourier coefficients of g, F1, F2
    gh, X = {}, Counter()
    for i in range(nA):
        for j in range(nA, d):
            gh[lam[i] - lam[j]] = gh.get(lam[i] - lam[j], 0) + rho[i, j]
    for I in (range(nA), range(nA, d)):
        for i in I:
            for j in I:
                X[lam[i] - lam[j]] += rho[i, j]
    p = [np.trace(rho[:nA, :nA]).real, np.trace(rho[nA:, nA:]).real]
    X2 = sum(abs(v) ** 2 for k, v in X.items() if k != 0) + abs(X[0] - 1) ** 2
    q = (Rr / N) ** 0.5
    check("F1", X2 ** 0.5, 2 * q)
    y = np.arange(4096) / 4096
    gx = sum(v * np.exp(2j * np.pi * k * y) for k, v in gh.items())
    Xx = sum(v * np.exp(2j * np.pi * k * y) for k, v in X.items()).real - 1
    Fx = 1 + Xx + 2 * gx.real
    check("F2a", (np.abs(gx) - (1 + Xx) / 2).max(), 0); check("F2b", (np.abs(gx + .5) ** 2 - Fx / 2 - Xx ** 2 / 4).max(), 0)
    g2 = sum((v * gh.get(-k, 0)) for k, v in gh.items()).real
    check("P3", mu, 1 / 3 + 8 / 9 * g2 + 6 * (eps ** .5 + q))
    # the same inequality without the lossy constants (this is what the proof really uses)
    cellof = np.floor(y * n + 1e-9).astype(int); onE = E[cellof] > 0
    Xp = np.maximum(Xx, 0)
    check("P3sharp", mu, 1 / 3 + 8 / 9 * g2 + 8 / 9 * (Xp + Xp ** 2 / 4).mean() + 8 / 9 * (onE * np.abs(gx + .5) * (1.5 + np.abs(gx))).mean(), 2e-3)
    # Proposition 4 (mu <= 1/2)
    eta = (1 - 2 * mu + 2 * eps + 4 * q) ** .5
    for t in rng.integers(1, n, 6):
        st = np.abs(E - np.roll(E, -t)).mean()
        At = (G[:nA].T * np.exp(2j * np.pi * lam[:nA] * t / n)) @ G[:nA].conj()
        check("P4", min(st, 1 - st) * np.linalg.svd(At, compute_uv=False).sum() / N, eta + q)
    # Proposition D
    r1 = np.diag(rho).real
    K = np.zeros((nA, nA), complex); pos = {b: j for j, b in enumerate(lam[nA:])}
    for i in range(nA):
        for i2 in range(nA):
            if i != i2 and r1[i] * r1[i2] > 1e-28:
                dd = lam[i2] - lam[i]
                K[i2, i] = sum(rho[i, nA + j] * np.conj(rho[i2, nA + pos[b + dd]]) for b, j in pos.items() if b + dd in pos) / (r1[i] * r1[i2]) ** .5
    check("D_HS", np.linalg.norm(K), Rr)
    for _ in range(4):
        mm = rng.normal(size=nA) + 1j * rng.normal(size=nA)
        Dm = {}
        for i in range(nA):
            for j in range(nA, d):
                k = lam[i] - lam[j]; Dm[k] = Dm.get(k, 0) + mm[i] * rho[i, j]
        v = r1[:nA] ** .5 * mm
        check("D", abs(sum(abs(z) ** 2 for z in Dm.values()) - (v.conj() @ K @ v)), (np.abs(mm).max() ** 2) / N)

print("Curated by Paata Ivanisvili")
print("tests:", dict(tests)); print("violations:", dict(viol)); print("smallest margin rhs-lhs:", {k: round(float(v), 4) for k, v in tight.items()})
for pr in (3, 5, 7, 11):
    F = range(pr); K = {(x, y, x * y % pr) for x in F for y in F}
    V = {l: [(s, l * s % pr, l * s * s % pr) for s in F] for l in range(1, pr)}
    U = {l: [(-t % pr, l * t % pr, l * t * t % pr) for t in F] for l in range(1, pr)}
    sub = lambda a, b: tuple((x - y) % pr for x, y in zip(a, b))
    c1 = all(sorted(sub(v, u) for v in V[l] for u in U[l]) == sorted(K) for l in V)
    c2 = all(max(Counter(sub(a, b) for a in S[l] for b in S[m]).values()) == 1 for S in (V, U) for l in V for m in V if l != m)
    print("Prop. C example p = %d: (1) %s (2) %s, N = %d" % (pr, c1, c2, pr - 1))
