# Curated by Paata Ivanisvili
# Numerical checks of the integrator for the paper zygmund-union-popular-differences.
# Finite sanity checks only; they prove nothing.
import random, math, itertools
from collections import Counter
import numpy as np
random.seed(5); rng = np.random.default_rng(5)

def R(S):
    c = Counter(a - b for a in S for b in S if a != b)
    return max(c.values()) if c else 0

def example(L, V):
    H = (L * V * V) ** 4 + 1
    x1 = {(s, t): random.randint(1, H) for s in range(V) for t in range(V)}
    r = {(i, v): random.randint(100 ** i * H, 2 * 100 ** i * H) for i in range(1, L) for v in range(V)}
    X = {}
    for z in x1:
        x = x1[z]; X[1, z] = x
        for i in range(1, L):
            x += r[i, z[0] if i % 2 else z[1]]; X[i + 1, z] = x
    return H, r, X

print("Proposition 7.2(a): L, V, R(A), R(B), popular labels as predicted, max of the other multiplicities")
for L, V in [(2, 6), (3, 5), (4, 5), (5, 4), (7, 3), (8, 4), (12, 3)]:
    H, r, X = example(L, V)
    A = [X[k] for k in X if k[0] % 2]; B = [X[k] for k in X if k[0] % 2 == 0]
    assert len(set(A) | set(B)) == L * V * V
    nu = Counter(a - b for a in A for b in B)
    lab = {(-r[i, v] if i % 2 else r[i, v]) for i in range(1, L) for v in range(V)}
    ok = len(lab) == (L - 1) * V and all(nu[k] == V for k in lab)
    print(L, V, R(A), R(B), ok, max(nu[k] for k in nu if k not in lab))

print("Potentials for chains (Corollary 1.7), random blocks: number of violations of (W2)")
bad = 0
for trial in range(300):
    t = random.randint(2, 9); first = random.choice("AB"); y = 0; blocks = []
    for i in range(1, t + 1):
        m = random.randint(1, 4); blocks.append(list(range(y, y + m))); y += m
    inA = lambda i: (i % 2 == 1) == (first == "A")
    pot = lambda i: (i // 2 if i % 2 else (i // 2 - 1 if first == "A" else i // 2))
    for i in range(1, t):
        for u in blocks[i - 1]:
            for w in blocks[i]:
                a, b, ia, ib = (u, w, i, i + 1) if inA(i) else (w, u, i + 1, i)
                bad += (pot(ia) - pot(ib)) != (1 if a > b else 0)
print(bad)

print("Lemma 3.1 for random projections; D consists of two shifted halves of C: max of sum x_r - bound (must be <= 0);")
print("(theta, number of r with w_r >= theta, 2M), only for theta with n >= M^2 R")
for trial in range(4):
    N = 120; C = random.sample(range(0, 40000), N); u, v = 10 ** 6, 10 ** 7
    D = [c + u for c in C[:N // 2]] + [c + v for c in C[N // 2:]]
    RR = max(R(C), R(D)); n = 100
    G = rng.normal(size=(N, n)); Q, _ = np.linalg.qr(np.vstack([G, G + .1 * rng.normal(size=(N, n))]))
    rho = (Q ** 2).sum(1) / n
    x = Counter(); w = Counter()
    for i, c in enumerate(C):
        for k, d in enumerate(D):
            x[c - d] += rho[i]; w[c - d] += math.sqrt(rho[i] * rho[N + k])
    worst = -9
    for M in (1, 2, 4, 8, 16, 32):
        top = sum(sorted(x.values())[-M:]); worst = max(worst, top - rho[:N].sum() - M * M * RR / (2 * n))
    res = [(th, sum(q >= th for q in w.values()), 2 * math.ceil(2 / th)) for th in (1, .5, .25, .2) if n >= math.ceil(2 / th) ** 2 * RR]
    print(round(worst, 4), "R =", RR, res)

print("|z+z'| >= (|z|+|z'|) cos(psi/2): max violation")
a = rng.normal(size=10 ** 5) + 1j * rng.normal(size=10 ** 5); b = rng.normal(size=10 ** 5) + 1j * rng.normal(size=10 ** 5)
psi = np.abs(np.angle(a / b)); print(float(np.max((abs(a) + abs(b)) * np.cos(psi / 2) - abs(a + b))))
