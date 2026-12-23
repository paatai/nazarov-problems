# Curated by Paata Ivanisvili
# Sanity checks (not used in the proofs) for Propositions 7, 9 and Remarks 8, 10; and the scan of the family in Section 2.3.
import numpy as np
from fractions import Fraction as Fr
from math import comb, factorial
from smin_search import minimizer, Psi, ratio
rng = np.random.default_rng(8)

# Proposition 9: exact identity of polynomials in x
def lag(n, al):
    if n < 0: return [Fr(0)]
    def gb(a, k):
        r = Fr(1)
        for i in range(k): r = r * (a - i) / (i + 1)
        return r
    return [gb(n + al, n - j) * (-1) ** j / Fr(factorial(j)) for j in range(n + 1)]
def add(p, q, s=Fr(1)):
    n = max(len(p), len(q)); return [(p[i] if i < len(p) else 0) + s * (q[i] if i < len(q) else 0) for i in range(n)]
def sq(p):
    r = [Fr(0)] * (2 * len(p) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(p): r[i + j] += a * b
    return r
def trim(p):
    while p and p[-1] == 0: p = p[:-1]
    return p
ok = True
for k in range(1, 15):
    A = [Fr(0)]
    for i in range(k): A = add(A, sq(lag(i, -1)))
    A = add(A, sq(lag(k - 1, 0)), Fr(-1)); B = [Fr(0)]
    if k >= 2:
        for n in range(k - 1): B = add(B, sq(lag(n, 0)), Fr(1, n + 1))
        B = add(B, sq(lag(k - 2, 1)), Fr(1, k - 1))
        for n in range(k - 2): B = add(B, sq(lag(n, 1)), Fr(1, (n + 1) * (n + 2)))
        B = [Fr(0)] + B
    ok &= trim(A) == trim(B)
print("Proposition 9, identity for k = 1..14, exact:", ok)

def delta(t, m, N):
    q = np.arange(N + 1); mom = np.exp(-1j * np.outer(q, t)) @ m; d = np.zeros(N + 1, complex); d[0] = 1
    for k in range(1, N + 1): d[k] = -2 * sum(l * mom[l] * d[k - l] for l in range(1, k + 1)) / k
    return d, mom
w7 = w7b = w10a = w10b = 0; bad8 = 0; badray = 0
for _ in range(300):
    n = rng.integers(1, 6); k = int(rng.integers(1, 8)); t = rng.uniform(0, 2 * np.pi, n); m = rng.uniform(0.05, 1.0, n)
    d, mom = delta(t, m, k); p = d[:k]; G = np.sum(abs(p) ** 2); v, c = minimizer(t, m, [k])
    th = rng.uniform(0, 2 * np.pi, 50); Z = np.exp(1j * np.outer(th, np.arange(k + 1)))
    w7 = max(w7, np.max(abs(Z @ v - (1 - d[k] / G * np.exp(1j * k * th) * np.conj(Z[:, :k] @ p))))); w7b = max(w7b, abs(c - 1 - abs(d[k]) ** 2 / G) / c)
    P = abs(np.exp(1j * np.outer(t, np.arange(k))) @ p) ** 2
    h = 1e-5; Gp = (np.sum(abs(delta(t, m * (1 + h), k)[0][:k]) ** 2) - np.sum(abs(delta(t, m * (1 - h), k)[0][:k]) ** 2)) / (2 * h)
    w10a = max(w10a, abs(Gp - 2 * np.sum(m * (G - P))) / (1 + abs(Gp)))
    ac = [np.sum(p[q:] * np.conj(p[:k - q])) for q in range(k)]
    w10b = max(w10b, abs(2 * sum(q * (ac[q] * np.conj(mom[q])).real for q in range(1, k)) + np.sum(np.arange(k) * abs(p) ** 2)) / G)
    if k <= 2 and P.min() > G * (1 + 1e-12): bad8 += 1
print(f"Proposition 7: max |v - (3.1)| = {w7:.1e}, relative error of ||v||^2 = {w7b:.1e};  Remark 10: (a) {w10a:.1e}, (b) {w10b:.1e};  Remark 8(a) violations: {bad8}")
# the family of Section 2.3 with 60 digits (double precision is not enough for large M), formulas of Section 2.1
import mpmath as mp
mp.mp.dps = 60
print("Family of Section 2.3, K = {2,3}, r = 0.9: quotient |v|^2/Psi_2 at the atoms; (|v|^2-||v||^2)/(Psi_2-||v||^2), the same divided by M^(1/4)")
for M in (60, 110, 120, 200, 380, 670, 2000, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8):
    M = mp.mpf(M); x = mp.sqrt((1 - mp.mpf(9) / 10 / mp.sqrt(M)) / M); cs = [1, x, 2 * x ** 2 - 1, 4 * x ** 3 - 3 * x]
    a, b, c = (2 * M * cs[q] for q in (1, 2, 3)); f1, f2, f3 = a, b + a * a / 2, c + a * b + a ** 3 / 6
    eta = -(f1 + f1 * f2 + f2 * f3) / (1 + f1 ** 2 + f2 ** 2); v = [1, f1 + eta, f2 + eta * f1, f3 + eta * f2]
    n2 = sum(w * w for w in v); val = sum(v[i] * v[j] * cs[abs(i - j)] for i in range(4) for j in range(4))
    t = mp.findroot(lambda t: 1 + 4 * t ** 2 + (2 * t + 2 * t ** 2) ** 2 - n2, (n2 / 4) ** mp.mpf("0.25")); Ps = (1 + 4 * t + 2 * t * t) ** 2
    q = (val - n2) / (Ps - n2)
    print(f"  M = {int(M):>9}: {mp.nstr(val / Ps, 8):>11}   {mp.nstr(q, 6):>8}   {mp.nstr(q / M ** mp.mpf('0.25'), 5)}")
r = mp.mpf(9) / 10; w = 1 + r * r
print("  limit of the last column by Section 2.3:", mp.nstr((64 * r / (9 * w * w)) / (2 * mp.sqrt(2) * (64 / (9 * w)) ** mp.mpf("0.75")), 6))
