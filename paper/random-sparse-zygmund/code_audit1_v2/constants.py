"""Auditor 1 (v2): recompute the explicit constants of Sections 9 and 11.3.

Usage: python3 constants.py > constants.txt
"""
import itertools
import math
import random

import numpy as np

LN10 = math.log(10)


def c_J(J, m):
    return (m / 2) * (m / 28) ** (2 * J - 2)


def bisect_log10(f, lo, hi, it=200):
    """Least y in [lo, hi] (n = 10^y) with f(y) True, f monotone False->True."""
    assert not f(lo) and f(hi)
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(mid):
            hi = mid
        else:
            lo = mid
    return hi


print("== Section 11.3: p=0.6, m=1/4, s=2, b=1")
p, m, s, b = 0.6, 0.25, 2, 1
c = c_J(s, m)
print(f"c_2(1/4) = {c:.6e} = 1/{1 / c:.1f}")
print(f"s(1-p) > p: {s * (1 - p):.2f} > {p}")


def L_of(y):
    return math.log(8) + (b + 1) * y * LN10


def cond(y):
    return (1 - p) * y >= math.log10(2) and \
        0.5 * (1 - p) * y >= math.log10(4100 * L_of(y) ** 2 / c ** 2)


def first_term_log10(y):
    L = L_of(y)
    return (math.log10(math.factorial(s)) + s * math.log10(1024 * L ** 3 / c ** 2)
            + (p - s * (1 - p)) * y)


y1 = bisect_log10(cond, 1, 1000)
y2 = bisect_log10(lambda y: first_term_log10(y) <= math.log10(0.5), 1, 2000)
print(f"conditions on n hold iff log10 n >= {y1:.3f}  (paper: n > 10^94)")
print(f"first term <= 1/2 iff log10 n >= {y2:.3f}  (paper: n > 10^223)")

print("\n== Theorem 1.11 constants")
print(f"#S <= 1/(4 tau^2) = 64^2/4 = {64 ** 2 / 4:.0f} (times L^3/c^2)")
print(f"1/(4 tau) = 64/4 = {64 / 4:.0f} (times L^(3/2)/c)")
print(f"136*sqrt(2) = {136 * math.sqrt(2):.4f} <= 193")
k3 = 16 * math.e / 3 * 0.5 * math.sqrt(2)
print(f"(16e/3)(1/2)sqrt(2) = {k3:.4f} <= 10.3")
Lmin, cmax = math.log(16), 0.5
print(f"10.3 L nu <= 6 L^2 nu / c needs 6L/c >= 10.3: min 6L/c = {6 * Lmin / cmax:.2f}")
print(f"(16/3) L tau sqrt(L) = c * 16/(3*64) = c/{3 * 64 / 16:.0f}")
print(f"68+193+6 = {68 + 193 + 6};  267/4100 = {267 / 4100:.5f} < 1/12 = {1 / 12:.5f}")
print(f"8 n e^(-L_n) = n^(-b): check n=10, b=1: {8 * 10 * math.exp(-math.log(8 * 10 ** 2)):.6f}")

print("\n== Lemma 9.1(b)")
lam = math.log(2)
print(f"lambda/2 + e^-lambda - 1 at log 2 = {lam / 2 + math.exp(-lam) - 1:.5f}"
      f" = -(1-log2)/2 = {-(1 - math.log(2)) / 2:.5f} <= -1/8")

print("\n== Remark 9.6: log(4*28^(2s-2)) <= 7s and 2/c_s(m) formula")
ok = all(math.log(4 * 28 ** (2 * t - 2)) <= 7 * t for t in range(1, 200))
print(f"log(4*28^(2s-2)) <= 7s for s=1..199: {ok};"
      f" max ratio {max(math.log(4 * 28 ** (2 * t - 2)) / t for t in range(1, 200)):.4f}")
for mm in (0.5, 0.1, 1e-3):
    for t in (1, 2, 3):
        assert math.isclose(2 / c_J(t, mm), 4 * 28 ** (2 * t - 2) * mm ** (-(2 * t - 1)))
        assert math.isclose(3 / (2 * c_J(t, mm)), 3 * 28 ** (2 * t - 2) * mm ** (-(2 * t - 1)))
print("2/c_J(m) = 4*28^(2J-2) m^-(2J-1) and 3/(2c_J) = 3*28^(2J-2) m^-(2J-1): ok")
print(f"2 log(2 e pi) = {2 * math.log(2 * math.e * math.pi):.4f}")

print("\n== Remark 10.8: phi(m) = m + (1-m) log(1-m)")
for mm in (0.25, 0.5):
    print(f"phi({mm}) = {mm + (1 - mm) * math.log(1 - mm):.4f}")

print("\n== Index claims on a grid of p in (1/2,1)")
bad = []
for i in range(1, 5000):
    pp = 0.5 + 0.5 * i / 5000
    q = 1 / (1 - pp)
    s1, s2 = math.floor(q), math.floor(2 * q)
    l1, l2 = math.ceil(q) - 1, math.ceil(2 * q) - 1
    if not s2 * (1 - pp) - pp > 1:
        bad.append(("s2", pp))
    if not l2 > s1 + 1:
        bad.append(("l2>s1+1", pp))
    if not (s1 * (1 - pp) > pp and (s1 - 1) * (1 - pp) <= pp):
        bad.append(("s1 least", pp))
    if abs(q - round(q)) > 1e-9 and s1 != l1:
        bad.append(("s1=l1", pp))
print(f"s_2(1-p)-p>1, l_2>s_1+1, s_1 least admissible, s_1=l_1: failures {bad[:5]}")

print("\n== Corollary 1.12(c) arithmetic")
for t in range(1, 30):
    x = 1 / (4 * (2 * t - 1))
    assert (1 - x) ** (2 * t - 1) >= 1 - (2 * t - 1) * x - 1e-15
    assert math.isclose(1 - (2 * t - 1) * x, 0.75)
print("x=1/(4(2s-1)): (1-x)^(2s-1) >= 3/4 and 3/(2*(3/4)c) = 2/c: ok")

print("\n== Lemma 8.1 (Fejer tail, k=1), exact via Parseval")
worst = 0.0
for L in list(range(1, 65)) + [128, 256, 512]:
    j = np.arange(1, L + 1)
    lens = np.linspace(0, 1, 4001)[1:-1]
    hat2 = (np.sin(np.pi * np.outer(lens, j)) / (np.pi * j)) ** 2
    inside = ((j / (L + 1)) ** 2 * hat2).sum(axis=1) * 2
    tail = lens - lens ** 2 - 2 * hat2.sum(axis=1)
    err = inside + tail
    ratio = err.max() / (3 / (np.pi * (L + 1)))
    worst = max(worst, ratio)
print(f"max over L, arc length of ||chi_I - sigma_L chi_I||^2 / (3/(pi(L+1))) = {worst:.4f} (<= 1)")

print("\n== Lemma 9.2 decoupling identity Y = 2 E_eta[M + M^*], ||M+M^*|| = ||M||")
rng = np.random.default_rng(1)
n = 8
A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
H = A + A.conj().T
np.fill_diagonal(H, 0)
xi = rng.integers(0, 2, n)
R = np.diag(xi)
Y = R @ H @ R
acc = np.zeros_like(Y)
maxdiff = 0.0
for eta in itertools.product((0, 1), repeat=n):
    I = np.diag(eta)
    J = np.eye(n) - I
    M = I @ Y @ J
    acc += M + M.conj().T
    maxdiff = max(maxdiff, abs(np.linalg.norm(M + M.conj().T, 2) - np.linalg.norm(M, 2)))
acc *= 2 / 2 ** n
print(f"max |Y - 2E[M+M*]| = {np.abs(Y - acc).max():.2e}; max | ||M+M*|| - ||M|| | = {maxdiff:.2e}")

print("\n== Lemma 9.3 coupling identity C(n-N,k-N)/(C(n,k)C(k,N)) = 1/C(n,N)")
okc = all(math.isclose(math.comb(nn - NN, kk - NN) / (math.comb(nn, kk) * math.comb(kk, NN)),
                       1 / math.comb(nn, NN))
          for nn in range(2, 30) for NN in range(1, nn + 1) for kk in range(NN, nn + 1))
print(f"identity holds for n<30: {okc}")

print("\n== Lemma 9.4 count of S-connected (s+1)-sets <= n s! (#S)^s (brute force)")
random.seed(3)
worst = 0.0
for _ in range(40):
    nn = random.randint(8, 16)
    half = random.sample(range(1, 6), random.randint(1, 3))
    S = set(half) | {-x for x in half}
    for ss in (1, 2, 3):
        cnt = 0
        for T in itertools.combinations(range(1, nn + 1), ss + 1):
            Tset, seen, stack = set(T), {T[0]}, [T[0]]
            while stack:
                v = stack.pop()
                for r in S:
                    if v + r in Tset and v + r not in seen:
                        seen.add(v + r)
                        stack.append(v + r)
            cnt += len(seen) == ss + 1
        worst = max(worst, cnt / (nn * math.factorial(ss) * len(S) ** ss))
print(f"max count / (n s! (#S)^s) = {worst:.4f} (<= 1)")

print("\n== Lemma 9.7 lattice count <= (2n+1)^rank M (D in a box, brute force)")
worst = 0.0
for _ in range(30):
    ss, K = random.randint(1, 3), random.randint(1, 3)
    Mx = np.array([[random.randint(-2, 2) for _ in range(K)] for _ in range(ss)])
    if random.random() < 0.3 and ss >= 2:
        Mx[-1] = Mx[0] * 2
    nn = random.randint(2, 6)
    rk = np.linalg.matrix_rank(Mx)
    pts = set()
    for D in itertools.product(range(-12, 13), repeat=K):
        w = Mx @ np.array(D)
        if np.all(np.abs(w) <= nn):
            pts.add(tuple(w))
    worst = max(worst, len(pts) / (2 * nn + 1) ** rk)
print(f"max #points / (2n+1)^rank = {worst:.4f} (<= 1)")
