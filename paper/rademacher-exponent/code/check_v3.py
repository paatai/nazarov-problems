"""Numerical checks for the version-3 additions to main.tex (Section 10 and the
one-pass statements of Section 11).

Single-threaded; standard library and numpy. Run:
    nice -n 10 timeout 600 python3 check_v3.py > check_v3.txt
Each check prints PASS/FAIL; the script exits with status 1 if any check fails.
These are spot checks of statements that are proved in the paper, not proofs.

Paper numbering (version 3): Theorem 1.6 (product sets; constants C_11, C_12),
Lemma 10.1 (Turan lemma for the distance to a subspace; identity (10.1); sharpness),
Lemma 10.3 (atoms), proof of Theorem 1.6 ((10.2), (10.3), the dimension of the bad
subspace, the averaging constant), Corollary 10.5 (C_13), Corollary 10.6 (stability),
Remark 10.8 (sharpness constants; the event A_d), Proposition 11.3(d), Lemma 11.5
(N = 1 iff tau > 1/(16 n^5); inequality (11.1)), Proposition 11.6 (elementary constants).
"""
import itertools
import math
import random
import sys
from fractions import Fraction

import numpy as np

FAILED = []
LOG2 = math.log(2)


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        FAILED.append(name)


rng = np.random.default_rng(20261209)
random.seed(20261209)

# ---------------------------------------------------------------------------
# Theorem 1.6: elementary constants.
# ---------------------------------------------------------------------------
kappa = Fraction(1, 20)
avg = (1 - kappa) ** 2 - (1 + kappa ** 2) / 2
check("Theorem 1.6: (1-k)^2 - (1+k^2)/2 = 0.40125 and half of it >= 1/5 (k = 1/20, exact)",
      avg == Fraction(40125, 100000) and avg / 2 >= Fraction(1, 5), "value %s" % avg)
check("Theorem 1.6: log 10 < 2 log 6 and 3 < 1.68 log 6",
      math.log(10) < 2 * math.log(6) and 3 < 1.68 * math.log(6),
      "2 log 6 - log 10 = %.4f, 1.68 log 6 = %.4f" % (2 * math.log(6) - math.log(10), 1.68 * math.log(6)))

ok = True
worst = 0.0
for _ in range(200000):
    p = math.exp(-rng.uniform(0, 60))
    g = math.exp(-rng.uniform(0, 60))
    c0 = math.exp(-rng.uniform(0, 8))
    A = math.exp(rng.uniform(math.log(2), 15))
    bound = 1 / c0 * math.log(6 / p)
    d = math.ceil(bound) - 1  # the largest integer < bound
    lp, lg = math.log(6 / p), math.log(2 * A / g)
    C11 = 2 / c0 + 4
    lhs = math.log(10) + 2 * math.log(1 / p) + (2 * d + 3) * math.log(A / g)
    rhs = C11 * lp * lg
    C12 = C11 * math.log2(6) * math.log2(2 * A)
    rhs2 = C12 * math.log(2 / (p * g)) ** 2
    worst = max(worst, lhs / rhs, rhs / rhs2)
    if lhs > rhs * (1 + 1e-12) or rhs > rhs2 * (1 + 1e-12):
        ok = False
check("Theorem 1.6: log(10/p^2) + (2d+3) log(A/g) <= C_11 l_p l_g <= C_12 log^2(2/(pg)) (random p, g, c_0, A; d < log(6/p)/c_0)",
      ok, "200000 samples, max ratio %.4f" % worst)

# ---------------------------------------------------------------------------
# Lemma 10.1: identity (10.1) (Gram determinant = Cauchy-Binet sum).
# ---------------------------------------------------------------------------
maxerr = 0.0
for _ in range(400):
    nI = int(rng.integers(1, 9))
    d = int(rng.integers(0, min(nI, 4) + 1))
    if d > 0:
        Z = rng.normal(size=(nI, d)) + 1j * rng.normal(size=(nI, d))
        Qm, _ = np.linalg.qr(Z)
        V = Qm[:, :d]
    else:
        V = np.zeros((nI, 0), dtype=complex)
    y = rng.normal(size=nI) + 1j * rng.normal(size=nI)
    dist2 = np.linalg.norm(y - V @ (V.conj().T @ y)) ** 2
    Amat = np.column_stack([y, V])
    cb = 0.0
    for S in itertools.combinations(range(nI), d + 1):
        cb += abs(np.linalg.det(Amat[list(S), :])) ** 2
    maxerr = max(maxerr, abs(dist2 - cb) / max(1.0, dist2))
check("Lemma 10.1, identity (10.1): dist(y,V)^2 = sum_S |det A_S(y)|^2 (random complex, |I| <= 8, d <= 4)",
      maxerr < 1e-9, "400 cases, max relative error %.2e" % maxerr)

# Sharpness example of Lemma 10.1.
ok = True
details = []
for d in range(1, 9):
    alpha = np.array([math.sqrt(d + 1) * math.comb(d, i) * (-1) ** (d - i) for i in range(d + 1)], dtype=float)
    u = np.ones(d + 1) / math.sqrt(d + 1)
    th = np.linspace(0, 1, 4001)[:-1]
    X = alpha[None, :] * np.exp(2j * np.pi * np.outer(th, np.arange(d + 1)))
    F = np.abs(X @ u) ** 2  # dist(x, u^perp)^2 = |<x, u>|^2 (u real)
    target = np.abs(np.exp(2j * np.pi * th) - 1) ** (2 * d)
    err = np.max(np.abs(F - target)) / max(1.0, np.max(target))
    meanF = F.mean()  # exact for trigonometric polynomials of degree < 4000
    ok_d = err < 1e-9 and abs(meanF - math.comb(2 * d, d)) < 1e-6 * math.comb(2 * d, d)
    for eps in [0.5, 0.2, 0.05, 0.01, 0.001]:
        t = np.linspace(0, eps, 20001)
        integrand = np.abs(np.exp(2j * np.pi * t) - 1) ** (2 * d)
        intG = 2 * np.trapezoid(integrand, t)
        ok_d = ok_d and intG <= np.pi ** (2 * d) * (2 * eps) ** (2 * d + 1) * (1 + 1e-9)
    ok = ok and ok_d
    details.append(d)
check("Lemma 10.1 sharpness: F = |e(theta)-1|^{2d}, int F = binom(2d,d), int_G F <= pi^{2d} m(G)^{2d+1}",
      ok, "d = 1..8, eps in {0.5, 0.2, 0.05, 0.01, 0.001}")


# ---------------------------------------------------------------------------
# A finite model: n signs, all 2^n sign patterns with equal weight.
# ---------------------------------------------------------------------------
def sign_patterns(n):
    return np.array(list(itertools.product([1.0, -1.0], repeat=n)))


def S_event(xi, mask):
    """S_{Omega_1} on C^n for the event given by a boolean mask over sign patterns."""
    w = mask.astype(float) / xi.shape[0]
    return (xi * w[:, None]).T @ xi


# Lemma 10.3 (atoms) and the event A_d.
ok = True
for n in range(1, 8):
    xi = sign_patterns(n)
    for s in range(1, n + 1):
        for J in itertools.combinations(range(n), s):
            eps_ = [random.choice([1.0, -1.0]) for _ in J]
            mask = np.all(xi[:, list(J)] == np.array(eps_), axis=1)
            S = S_event(xi, mask)
            pX = mask.mean()
            c = rng.normal(size=n) + 1j * rng.normal(size=n)
            lhs = np.real(np.conj(c) @ S @ c)
            rhs = 2.0 ** (-s) * (abs(sum(e * c[j] for e, j in zip(eps_, J))) ** 2
                                 + sum(abs(c[k]) ** 2 for k in range(n) if k not in J))
            ev = np.linalg.eigvalsh(S)
            dX = int(np.sum(ev < pX / 2 - 1e-12))
            if abs(pX - 2.0 ** (-s)) > 1e-15 or abs(lhs - rhs) > 1e-10 or dX != s - 1:
                ok = False
check("Lemma 10.3: <S_X c,c> = 2^{-s}(|sum eps_j c_j|^2 + sum_{k not in J}|c_k|^2) and d_X = s - 1 (exact enumeration)",
      ok, "n <= 7 signs, all J")

ok = True
for d in range(1, 4):
    n = 2 * d
    xi = sign_patterns(n)
    mask = np.all(xi[:, 0::2] == xi[:, 1::2], axis=1)
    S = S_event(xi, mask)
    pA = mask.mean()
    ev = np.linalg.eigvalsh(S)
    if abs(pA - 2.0 ** (-d)) > 1e-15 or int(np.sum(ev < pA / 2 - 1e-12)) != d:
        ok = False
check("Remark 10.8(c): P(A_d) = 2^{-d} and d_{A_d} = d (exact enumeration, d <= 3)", ok)

# Proof of Theorem 1.6 on the finite model: dim V~ <= d + 1, identity (10.2), the sandwich (10.3),
# the averaging bound and int F >= p/5. Frequencies 0..n-1, so a uniform grid of 4n points in theta
# integrates the trigonometric polynomials below exactly.
ok_dim = ok_id = ok_sand = ok_avg = True
min_ratio = float("inf")
cases = 0
for trial in range(3000):
    n = int(rng.integers(1, 7))
    xi = sign_patterns(n)
    Npat = xi.shape[0]
    mask = rng.random(Npat) < rng.uniform(0.05, 1.0)
    if not mask.any():
        mask[int(rng.integers(Npat))] = True
    p = mask.mean()
    a = rng.normal(size=n) + 1j * rng.normal(size=n)
    a /= np.linalg.norm(a)
    mode = trial % 3
    if mode == 0:
        b = np.zeros(Npat, dtype=complex)
    elif mode == 1:
        b = (rng.uniform(-1, 1, Npat) + 1j * rng.uniform(-1, 1, Npat)) / 20 / math.sqrt(2)
    else:  # adversarial: b close to (1/20) times a sign that f contains
        b = xi[:, int(rng.integers(n))] * np.exp(2j * np.pi * rng.random()) / 20
    k = 1 / 20
    bp = b / k
    # Psi as a matrix from C^{n+1} to L^2(Omega_1) with weights 1/Npat
    Psi = np.column_stack([xi, -bp]) * mask[:, None] / math.sqrt(Npat)
    St = Psi.conj().T @ Psi
    S1 = St[:n, :n]
    d = int(np.sum(np.linalg.eigvalsh(S1) < p / 2 - 1e-12))
    evt, U = np.linalg.eigh(St)
    low = evt < p / 2 - 1e-12
    if np.sum(low) > d + 1:
        ok_dim = False
    P = U[:, ~low] @ U[:, ~low].conj().T
    M = 4 * n + 4
    th = np.arange(M) / M
    Fs, Qs = [], []
    for t in th:
        x = np.concatenate([a * np.exp(2j * np.pi * np.arange(n) * t), [k]])
        q = np.real(x.conj() @ St @ x)
        fval = xi @ (a * np.exp(2j * np.pi * np.arange(n) * t)) - b
        direct = np.sum(np.abs(fval) ** 2 * mask) / Npat
        if abs(q - direct) > 1e-10:
            ok_id = False
        F = np.real(np.linalg.norm(P @ x) ** 2)
        if not (p / 2 * F <= q + 1e-12 and q <= p / 2 * (1 + k ** 2) + 2 * F + 1e-12):
            ok_sand = False
        Fs.append(F)
        Qs.append(q)
    if np.mean(Qs) < p * (1 - k) ** 2 - 1e-12:
        ok_avg = False
    min_ratio = min(min_ratio, np.mean(Fs) / p)
    cases += 1
check("proof of Theorem 1.6 (finite model, n <= 6 signs): dim V~ <= d_{Omega_1} + 1", ok_dim, "%d cases" % cases)
check("proof of Theorem 1.6: identity (10.2) and the sandwich (10.3) on a grid", ok_id and ok_sand)
check("proof of Theorem 1.6: int <S~x,x> >= p(1-k)^2 and int F >= p/5 (exact grid means)",
      ok_avg and min_ratio >= 0.2 - 1e-12, "min (int F)/p = %.4f" % min_ratio)

# ---------------------------------------------------------------------------
# Corollary 10.5(a): the constant C_13.
# ---------------------------------------------------------------------------
ok = True
for s in range(0, 201):
    for A in [2, 3, 10, 1e3, 1e6, 1e12]:
        lhs = math.log2(10) + 2 * s + (2 * s + 3) * math.log2(A)
        rhs = (s + 1) * (math.log2(10) + 3 * math.log2(A))
        ok = ok and lhs <= rhs * (1 + 1e-12)
for _ in range(100000):
    Lam = math.log(2) + rng.exponential(10)
    A = math.exp(rng.uniform(math.log(2), 30))
    ok = ok and (math.log(A / 2) + Lam <= math.log2(A) * Lam * (1 + 1e-12)) \
        and (math.log(10) <= math.log2(10) * Lam * (1 + 1e-12))
check("Corollary 10.5(a): log2 10 + 2s + (2s+3) log2 A <= C_13 (s+1); log(A/mu) <= log2 A * Lambda", ok)

# ---------------------------------------------------------------------------
# Corollary 10.6: stability constants.
# ---------------------------------------------------------------------------
v0 = 20 * math.log(2) ** 2
vs = np.linspace(0, 200, 200001)
h = (2.39 + 2 * vs) * np.exp(-vs)
ok = v0 > 9.6 and 1 + math.log(4) <= 2.39 and np.all(np.diff(h) < 0) and 9 * (2.39 + 19.2) * math.exp(-9.6) < 0.5
check("Corollary 10.6: 20 log^2 2 > 9.6, 1 + log 4 <= 2.39, (2.39+2v)e^{-v} decreasing, 9(2.39+19.2)e^{-9.6} < 1/2",
      ok, "20 log^2 2 = %.4f, 9(2.39+19.2)e^{-9.6} = %.5f" % (v0, 9 * 21.59 * math.exp(-9.6)))
ok = True
for _ in range(200000):
    a = rng.exponential(1000)
    Lam = math.log(2) + rng.exponential(20)
    logdelta = -(2 * a + 20) * Lam ** 2
    # log of 9 delta (1 + log(4/delta)) versus log of (1/2) e^{-a Lam^2}
    lhs = math.log(9) + logdelta + math.log(1 + math.log(4) - logdelta)
    rhs = math.log(0.5) - a * Lam ** 2
    ok = ok and lhs <= rhs
for dl in np.exp(-np.linspace(0, 700, 7001)):
    ok = ok and 8 * dl * (1 + math.log(4 / dl)) + dl / 200 <= 9 * dl * (1 + math.log(4 / dl))
check("Corollary 10.6(b): 9 delta (1 + log(4/delta)) <= (1/2) e^{-a Lambda^2} at delta = e^{-(2a+20)Lambda^2}; 8x+x/200 <= 9x",
      ok, "200000 samples")

# ---------------------------------------------------------------------------
# Remark 10.8(a), (b): sharpness constants.
# ---------------------------------------------------------------------------
ok = True
for N in range(1, 401):
    ok = ok and math.log(12) + 2 * N * math.log(2) <= 3.88 * N
    ok = ok and 2 ** (2 * N) / (2 * math.sqrt(2 * N)) >= 1
    ok = ok and Fraction(math.comb(4 * N, 2 * N), 16 ** N) ** 2 * 8 * N >= 1  # binom(4N,2N)16^{-N} >= (2 sqrt(2N))^{-1}
ok = ok and 2 / 7.76 >= 0.25 and 2 * math.pi / (4 * math.pi ** 2) <= math.sqrt(1 / (4 * math.pi ** 2)) * (1 + 1e-15)
for _ in range(100000):
    A = math.exp(rng.uniform(math.log(2), 20))
    eps = min(1 / (4 * math.pi ** 2), 1 / A) * math.exp(-rng.exponential(5))
    N = int(rng.integers(1, 300))
    logp6 = math.log(6) + (2 * N + 1) * math.log(2)
    lhs = 2 * N * math.log(1 / eps)
    ok = ok and lhs >= 0.25 * logp6 * math.log(A / eps) and 2 * math.pi * eps <= math.sqrt(eps) * (1 + 1e-12)
check("Remark 10.8(a): log 12 + 2N log 2 <= 3.88N, binom(4N,2N)16^{-N} >= 1/(2 sqrt(2N)), 2N log(1/eps) >= (1/4) log(6/p) log(2A/g)",
      ok, "N <= 400; 100000 random (A, eps, N)")
ok = True
for N in range(1, 7):
    nrm = math.comb(4 * N, 2 * N) / 16 ** N
    for eps in [1e-2, 1e-3, 1e-4]:
        t = np.linspace(0, eps, 20001)
        intE = 2 ** (-2 * N - 1) * 2 * np.trapezoid(np.sin(2 * np.pi * t) ** (4 * N), t)
        p, g = 2.0 ** (-2 * N - 1), 2 * eps
        ok = ok and intE / nrm <= 2 * math.sqrt(2 * N) * math.pi ** (4 * N) * p * g ** (4 * N + 1)
check("Remark 10.8(b): int_E |f_N|^2 <= 2 sqrt(2N) pi^{4N} p g^{4N+1} ||f_N||^2 (numerical integration)", ok, "N <= 6")

# ---------------------------------------------------------------------------
# Proposition 11.3(d).
# ---------------------------------------------------------------------------
check("Proposition 11.3(d): 2 log(20/19) <= 0.11", 2 * math.log(20 / 19) <= 0.11, "%.5f" % (2 * math.log(20 / 19)))

# ---------------------------------------------------------------------------
# Lemma 11.5.
# ---------------------------------------------------------------------------


def N_of(n, tau):
    Mn = 8 * n ** 5
    if Mn * tau <= 1:
        return math.floor(1 / (Mn * tau))
    return 1


ok = True
for n in [2, 3, 10, 25, 100, 1000, 10873]:
    thr = Fraction(1, 16 * n ** 5)
    for num in range(1, 400):
        tau = thr * Fraction(num, 200)  # from thr/200 to about 2 thr
        ok = ok and ((N_of(n, tau) == 1) == (tau > thr))
        if N_of(n, tau) >= 2:
            M = 1 / (N_of(n, tau) * tau)
            ok = ok and 8 * n ** 5 <= M < 16 * n ** 5
check("Lemma 11.5: N = 1 iff tau > 1/(16 n^5); if N >= 2 then 8n^5 <= M < 16n^5 (exact rationals)", ok)

viol = 0
configs = 0
maxratio = 0.0
for _ in range(3000):
    m = 480
    Ndiv = random.choice([d for d in range(1, m + 1) if m % d == 0 and d <= 60])
    Mc = m // Ndiv  # cells per interval of the partition
    G = np.zeros(m, dtype=bool)
    for _r in range(random.randint(1, 6)):
        a0 = random.randrange(m)
        ln = random.randint(1, m // 3)
        G[(a0 + np.arange(ln)) % m] = True
    G &= rng.random(m) < rng.uniform(0.3, 1.0)
    gam = random.uniform(0.01, 0.99)
    W = np.zeros(m, dtype=bool)
    for i in range(Ndiv):
        if G[i * Mc:(i + 1) * Mc].sum() >= gam * Mc:
            W[i * Mc:(i + 1) * Mc] = True
    B = ~W
    Gt = G | W
    for s in range(0, Mc + 1):
        shifted = np.roll(Gt, s)
        lhs = int(np.sum(shifted & ~Gt)) * Mc
        rhs = s * int(W.sum()) + 2 * Mc * int(np.sum(G & B))
        if lhs > rhs:
            viol += 1
        if rhs > 0:
            maxratio = max(maxratio, lhs / rhs)
        configs += 1
check("Lemma 11.5, inequality (11.1) per section (exact, Z/480, integer shifts 0 <= s <= M tau)",
      viol == 0, "%d (configuration, s) pairs, %d violations, max LHS/RHS = %.4f" % (configs, viol, maxratio))
ok = all(Fraction(3 * n ** 4, 8 * n ** 5) + Fraction(1, 8 * n) == Fraction(1, 2 * n)
         and Fraction(2 * n ** 4, 8 * n ** 5) + Fraction(1, 16 * n) < Fraction(1, 2 * n)
         and 3 * n ** 4 < 8 * n ** 5 for n in range(1, 2000))
check("Lemma 11.5: 3n^4/(8n^5) + 1/(8n) = 1/(2n), 2n^4/(8n^5) + 1/(16n) < 1/(2n), 3n^4 < 8n^5", ok)

# ---------------------------------------------------------------------------
# Proposition 11.6: elementary constants (B = 2000, L >= 2e).
# ---------------------------------------------------------------------------
B = 2000
nmin = B * 2 * math.e
ok = math.log(nmin) / nmin < 0.01 and 3 * (1 - 0.016) ** 2 >= 2.9 and 3 * math.log(2) * 0.87 ** 2 >= 1.3
ok = ok and (2 * math.e - math.log(2) >= 0.87 * 2 * math.e)
us = np.linspace(1e-9, 1, 100001)
ok = ok and bool(np.all(np.log1p(us) >= us / 2))
uu = np.linspace(3, 1e6, 200001)
ok = ok and bool(np.all(np.diff(np.log(uu) / uu) < 0))
for _ in range(100000):
    L = 2 * math.e + rng.exponential(50)
    n = rng.uniform(B * L, 2 * B * L)
    C = rng.exponential(10)
    Cpp = 2 * B * C * (math.log(2 * B) + 1)
    ok = ok and C * n * math.log(n) <= Cpp * L * math.log(L) * (1 + 1e-12) and C * n <= Cpp * L
    gi = math.log(n) / n
    ok = ok and gi < 0.01 and gi <= 0.016 * L
check("Proposition 11.6: log n/n < 1/100, 3(0.984)^2 >= 2.9, L - log 2 >= 0.87L, 3 log2 0.87^2 >= 1.3, log(1+u) >= u/2, C'' = 2BC(log 2B + 1)",
      ok)

print()
if FAILED:
    print("FAILED: " + ", ".join(FAILED))
    sys.exit(1)
print("ALL PASS")
