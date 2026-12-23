# Curated by Paata Ivanisvili
# Exact tests of Statements 1-4 (evidence only; the proofs do not use this program).
# delta = polynomial with Gaussian integer coefficients, delta^(0)=1. The Hermitian Gram matrix of n vectors is written as a real symmetric
# integer matrix of size 2n, whose determinant is D(S)^2. So all comparisons are comparisons of integers.
import random, sys
from functools import lru_cache
import numpy as np
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def det(M):                                         # Bareiss, exact
    M = [r[:] for r in M]; n = len(M); s = 1; p = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            i = next((i for i in range(k + 1, n) if M[i][k]), None)
            if i is None: return 0
            M[k], M[i] = M[i], M[k]; s = -s
        for i in range(k + 1, n):
            for j in range(k + 1, n): M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // p
        p = M[k][k]
    return s * M[-1][-1] if n else 1

class Delta:
    def __init__(self, c): self.c = c; self.cache = {}; self.norm2 = sum(a * a + b * b for a, b in c)
    def co(self, k): return self.c[k] if 0 <= k < len(self.c) else (0, 0)
    @lru_cache(None)
    def ip(self, s, t):                             # <C_s,C_t> = sum_m conj(d(s-m)) d(t-m)
        re = im = 0
        for m in range(min(s, t) + 1):
            a, b = self.co(s - m); c, d = self.co(t - m); re += a * c + b * d; im += a * d - b * c
        return re, im
    def D2(self, S):                                # D(S)^2
        S = tuple(sorted(S))
        if S not in self.cache:
            n = len(S); M = [[0] * (2 * n) for _ in range(2 * n)]
            for i in range(n):
                for j in range(n):
                    re, im = self.ip(S[i], S[j]); M[i][j] = M[i + n][j + n] = re; M[i][j + n] = -im; M[i + n][j] = im
            self.cache[S] = det(M)
        return self.cache[S]
    def cost4(self, K):                             # numerator and denominator of cost^4 = (D(K)/D({0} u K))^2, from the definition (distance formula)
        return (self.D2(K), self.D2(set(K) | {0})) if K else (1, 1)

def rnd_delta(deg, size):
    return Delta([(1, 0)] + [(random.randint(-size, size), random.randint(-size, size)) if random.random() < .7 else (0, 0) for _ in range(deg)])
def sub(lo, hi, p): return {i for i in range(lo, hi + 1) if random.random() < p}

n1 = n2 = n3 = n4 = nform = 0; tight = 0.0
for _ in range(400):
    d = rnd_delta(random.randint(1, 12), random.choice([1, 2, 5]))
    W = sub(0, 7, .6) or {0}; T = {t for t in W if random.random() < .5}
    y1 = random.randint(0, 6); y = y1 + random.randint(0, 6)
    assert d.D2({y1 + t for t in T}) <= d.D2({y + t for t in T}); n1 += 1
    assert d.D2({y + t for t in T}) * d.D2({y1 + t for t in W}) <= d.D2({y + t for t in W}) * d.D2({y1 + t for t in T}); n2 += 1
    K = sub(1, 12, .4) or {3}
    assert d.D2(K | {0}) == d.D2({k - 1 for k in K}); nform += 1                  # Lemma 1(a) of the report
    # direct minimization in floating point
    nmax = max(K); c = np.array([complex(*d.co(k)) for k in range(nmax + 1)]); R = np.array([[c[k - m] if m <= k else 0 for m in range(nmax + 1)] for k in sorted(K)] + [[1] + [0] * nmax])
    v = np.linalg.lstsq(R, np.array([0] * len(K) + [1], complex), rcond=None)[0]; val = (np.abs(v) ** 2).sum()
    assert abs(val - (d.D2(K) / d.D2({k - 1 for k in K})) ** .5) < 1e-6 * val
for _ in range(1500):
    d = rnd_delta(random.choice([3, 10, 40]), random.choice([1, 2, 5])); L = random.choice([0, 0, 1, 2, 3]); w = random.randint(0, 2); q = random.randint(1, 5)
    Ks = []; last = L
    for j in range(q):
        x = last + 1 + random.choice([0, 0, 1, 2, 3, random.randint(0, 12)]); Ks.append({x} | {x + i for i in range(1, w + 1) if random.random() < .5}); last = max(Ks[-1])
    if last > 60: continue
    xs = [min(k) for k in Ks]; r = next(r for r in range(1, q + 1) if all(xs[j] - max(Ks[j - 1]) - 1 >= xs[j - r] for j in range(r, q)))
    s = min(q, r); A = set(range(1, L + 1)).union(*Ks); a, b = d.cost4(A); a0, b0 = d.cost4(set(range(1, L + 1)))
    P = 1
    for j in range(q - s, q): P *= d.D2(range(xs[j], xs[j] + w + 1))
    assert a * b0 <= a0 * P * b, ("Statement 3", d.c, Ks, L, w, r); n3 += 1
    assert P <= d.norm2 ** (2 * s * (w + 1)); tight = max(tight, (a * b0 / (a0 * P * b)))
    if L == 0 and q > 1:
        eta = max(max(Ks[j - 1]) / xs[j] for j in range(1, q)) + 1e-12
        if eta < 1:
            Rn = next(i for i in range(1, 10 ** 6) if eta ** i < 1 - eta); assert r <= Rn and a <= b * d.norm2 ** (2 * Rn * (w + 1)); n4 += 1
print(f"Statement 1: {n1} random cases, Statement 2: {n2}, formula cost^2 = D(K)/D(K-1) and direct minimization: {nform}, Statement 3: {n3}, Statement 4: {n4}: all hold")
print(f"largest quotient (cost^4)/(bound of Statement 3)^2 among the random cases: {tight:.4f}")

# the condition on the distances cannot be weakened by 1 (r=1, w=0): delta = 1+a z^x, K_1={x}, K_2={2x}
for x in (1, 2, 5):
    d = Delta([(1, 0)] + [(0, 0)] * (x - 1) + [(3, 0)]); a, b = d.cost4({x, 2 * x}); P = d.D2({2 * x})
    print(f"delta=1+3z^{x}, K_1={{{x}}}, K_2={{{2*x}}}: distance x_2-x_1-1 = {x-1} (needed: {x}); cost^2 = {(a/b)**.5:.1f}, D(x_2) = {P**.5:.1f}, violated: {a > P * b}")
# the exponent s(w+1): delta = 1-Az, K=[1,s(w+1)] cut into s intervals of length w+1
A = 3
for s, w in ((1, 0), (1, 2), (2, 1), (3, 1)):
    d = Delta([(1, 0), (-A, 0)]); K = range(1, s * (w + 1) + 1); a, b = d.cost4(set(K)); print(f"delta=1-3z, s={s}, w={w}: cost^2 = {(a/b)**.5:.0f}, (||delta||^2-1)^(s(w+1)) = {A ** (2 * s * (w + 1))}, upper bound {d.norm2 ** (s * (w + 1))}")

# Remark A of the report: any finite set W with 0 in W in place of [0,w]; K_j subset x_j+W, exponent #W in place of w+1,
# cost(K)^2 <= cost([1,L])^2 prod_{last s} D(x_j+W) / D(W)^s <= cost([1,L])^2 ||delta||^(2 s #W)
nA = 0; tA = 0.0
while nA < 1500:
    d = rnd_delta(random.choice([3, 10, 40]), random.choice([1, 2, 5])); L = random.choice([0, 0, 1, 2]); W = {0} | set(random.sample(range(1, 9), random.randint(0, 2))); q = random.randint(1, 4); Ks = []; last = L
    for j in range(q):
        x = last + 1 + random.choice([0, 0, 1, 2, random.randint(0, 14)]); Ks.append({x} | {x + i for i in W if random.random() < .7}); last = max(Ks[-1])
    if last > 60: continue
    xs = [min(k) for k in Ks]; r = next(r for r in range(1, q + 1) if all(xs[j] - max(Ks[j - 1]) - 1 >= xs[j - r] for j in range(r, q))); s = min(q, r)
    a, b = d.cost4(set(range(1, L + 1)).union(*Ks)); a0, b0 = d.cost4(set(range(1, L + 1))); P = 1
    for j in range(q - s, q): P *= d.D2({xs[j] + t for t in W})
    DW = d.D2(W) ** s; assert DW >= 1 and a * b0 * DW <= a0 * P * b and P <= d.norm2 ** (2 * s * len(W)); nA += 1; tA = max(tA, a * b0 * DW / (a0 * P * b))
print(f"Remark A (pattern W): {nA} random cases hold, largest quotient {tA:.4f}")
