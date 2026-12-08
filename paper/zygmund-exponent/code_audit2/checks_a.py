"""Paper audit 2: numerical spot checks (evidence only, not proof).

Run single-threaded:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 checks_a.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import itertools
import numpy as np
from collections import Counter

rng = np.random.default_rng(20261208)
E = math.e
PI = math.pi


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def S_p(p):
    return [2 * p * k + (k * k % p) for k in range(p)]


def R_of(L):
    c = Counter(a - b for a in L for b in L if a != b)
    return max(c.values()) if c else 0


def gram_arc(L, center, length):
    """Matrix <chi_J e_l', e_l> = hat chi_J(l - l') for J=[center-length/2, center+length/2]."""
    L = np.asarray(L, dtype=float)
    D = L[:, None] - L[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        M = np.where(D == 0, length,
                     np.sin(PI * D * length) / (PI * np.where(D == 0, 1, D)))
    M = M * np.exp(-2j * PI * D * center)
    return M


print("== Lemma 6.1 (Erdos-Turan sets): R(S_p)=1, gaps >= p+1, S_p in [0,2p^2)")
for p in primes_upto(60)[1:]:
    S = S_p(p)
    gaps = min(b - a for a, b in zip(S, S[1:]))
    assert R_of(S) == 1 and gaps >= p + 1 and max(S) < 2 * p * p, p
print("   ok for odd primes p <= 59")

print("== Prop 6.2(i): C(J_p,S_p) >= (3pi/2) e^{2p}, l_p = 2/(3 pi e^2 p)")
import mpmath as mp
mp.mp.dps = 120
for p in [3, 5, 7, 11, 13]:
    S = S_p(p)
    lp = mp.mpf(2) / (3 * mp.pi * mp.e ** 2 * p)
    n = len(S)
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = S[i] - S[j]
            M[i, j] = lp if d == 0 else mp.sin(mp.pi * d * lp) / (mp.pi * d)
    ev = mp.eigsy(M)[0]
    lam_min = min(ev)
    C = 1 / lam_min
    bound = 1.5 * mp.pi * mp.e ** (2 * p)
    print(f"   p={p:2d}: log C = {float(mp.log(C)):9.3f}  log bound = {float(mp.log(bound)):8.3f}  ok={C >= bound}")
    assert C >= bound

print("== Prop 6.5: >= ceil(p/2) eigenvalues of T_J in [0, mu p 4^{1-p}], mu = 1/(12 pi e p)")
for p in [3, 5, 7, 11]:
    S = S_p(p)
    mu = mp.mpf(1) / (12 * mp.pi * mp.e * p)
    n = len(S)
    M = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            d = S[i] - S[j]
            M[i, j] = mu if d == 0 else mp.sin(mp.pi * d * mu) / (mp.pi * d)
    ev = sorted(mp.eigsy(M)[0])
    thr = mu * p * mp.mpf(4) ** (1 - p)
    cnt = sum(1 for x in ev if x <= thr)
    print(f"   p={p:2d}: #eig <= thr = {cnt}, ceil(p/2) = {math.ceil(p/2)}, thr <= mu/4: {thr <= mu/4}")
    assert cnt >= math.ceil(p / 2) and thr <= mu / 4

print("== Prop 6.3: R(Lambda_inf) = 1 for the first blocks (p_1 = 3, 5)")
for p1 in [3, 5]:
    blocks = []
    p = p1
    X = 0
    import sympy
    for l in range(2):
        B = [5 * p * p + a for a in S_p(p)]
        blocks.append(B)
        X = max(B)
        p = sympy.nextprime(max(2 * X + 1, p))
    Lam = sorted(set(itertools.chain(*blocks)))
    print(f"   p1={p1}: blocks of sizes {[len(b) for b in blocks]}, max = {max(Lam)}, R = {R_of(Lam)}")
    assert R_of(Lam) == 1

print("== Lemma 3.4 inequality |z - zeta| <= 2/(1+r) |z - r zeta| on |z|=1")
worst = 0.0
for _ in range(20000):
    r = rng.uniform(0, 1) if rng.uniform() < 0.5 else rng.uniform(0, 5)
    zeta = np.exp(2j * PI * rng.uniform())
    z = np.exp(2j * PI * rng.uniform())
    lhs = abs(z - zeta)
    rhs = 2 / (1 + r) * abs(z - r * zeta)
    worst = max(worst, lhs / rhs if rhs > 0 else 0)
print(f"   max lhs/rhs over samples = {worst:.6f} (must be <= 1)")

print("== Lemma 5.5 (root reflection): |P(w^K)| <= (2K)^d |q(w)| with P monic, deg <= n")
worst = 0.0
for trial in range(3000):
    n = int(rng.integers(1, 9))
    a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
    if trial % 3 == 0:  # roots near or on the circle, clustered
        roots = np.exp(2j * PI * rng.uniform(0, 0.05, size=n)) * rng.uniform(0.5, 2.0, size=n)
        a = np.poly(roots)[::-1].astype(complex)
    a = a / np.linalg.norm(a)
    K = int(rng.integers(1, 7))
    coeffs_desc = a[::-1]
    while abs(coeffs_desc[0]) < 1e-14:
        coeffs_desc = coeffs_desc[1:]
    d = len(coeffs_desc) - 1
    w_roots = np.roots(coeffs_desc) if d > 0 else np.array([])
    v = np.array([wr if abs(wr) <= 1 else 1 / np.conj(wr) for wr in w_roots])
    th = np.linspace(0, 1, 4001)
    w = np.exp(2j * PI * th)
    qw = np.polyval(coeffs_desc, w)
    Pw = np.ones_like(w)
    for vi in v:
        Pw = Pw * (w ** K - vi ** K)
    ratio = np.max(np.abs(Pw) / ((2 * K) ** d * np.maximum(np.abs(qw), 1e-300)))
    worst = max(worst, ratio)
print(f"   max |P(w^K)| / ((2K)^d |q(w)|) = {worst:.4f} (must be <= 1)")

print("== Lemma 4.2: mu(E minus E_t) <= K n t for unions of K arcs (grid check)")
G = 20000
worst = 0.0
for _ in range(300):
    K = int(rng.integers(1, 6))
    E_ = np.zeros(G, dtype=bool)
    for _k in range(K):
        a0 = int(rng.integers(0, G))
        ln = int(rng.integers(1, G // (2 * K)))
        idx = (a0 + np.arange(ln)) % G
        E_[idx] = True
    mu = E_.mean()
    if mu >= 1:
        continue
    n = max(1, int(8 / mu)) if rng.uniform() < 0.3 else int(rng.integers(1, 12))
    tg = int(rng.integers(1, 200))
    Et = E_.copy()
    for k in range(1, n + 1):
        Et &= np.roll(E_, -k * tg)
    loss = (E_ & ~Et).mean()
    worst = max(worst, loss / (K * n * tg / G))
print(f"   max mu(E\\E_t)/(K n t) = {worst:.4f} (must be <= 1)")

print("== Cor 4.5: {|f|^2 < s} has at most N components (random trig polys of span N)")
bad = 0
for _ in range(400):
    N = int(rng.integers(1, 12))
    supp = np.sort(rng.choice(N + 1, size=int(rng.integers(2, N + 2)) if N >= 1 else 1, replace=False))
    if len(supp) < 2:  # |f|^2 constant: the paper treats this case separately
        continue
    c = rng.normal(size=len(supp)) + 1j * rng.normal(size=len(supp))
    x = np.linspace(0, 1, 20001)[:-1]
    f = (c[None, :] * np.exp(2j * PI * np.outer(x, supp))).sum(1)
    h = np.abs(f) ** 2
    s = np.quantile(h, rng.uniform(0.05, 0.95))
    F = h < s
    comps = np.sum(F & ~np.roll(F, 1))
    if F.all():
        comps = 1
    if comps > N:
        bad += 1
print(f"   violations: {bad} of 400")
