"""Audit tests of Lemma 1 (Moebius bookkeeping), Lemma 2 (antipodal transfer), the code_A DP, and the
golden-rotation identity (Prop 7.4).  Evidence only.  Single-threaded."""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from core import switching_sequences, log_R, log_I_brute, log_I_dp, exponents, exponents_by_count

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_A"))
from ikey import log_I as log_I_A  # constructor's DP, only to cross-check

rng = np.random.default_rng(20261207)

# 1. exponent bookkeeping, every switching sequence, q <= 12
bad = 0
cnt = 0
for q in range(1, 13):
    for n in switching_sequences(q):
        e1 = exponents(n, q)
        e2 = exponents_by_count(n, q)
        cnt += 1
        if not (np.array_equal(e1[1:], e2[1:]) and e2[0] == 1 - q and e1[1:].min() >= 0 and e1[1:].sum() == q - 1):
            bad += 1
print("Lemma 1 exponent bookkeeping: %d switching sequences (q<=12), mismatches = %d" % (cnt, bad))

# 2. Lemma 1 identity for generic complex Moebius maps (not circle preserving), all n, q <= 9
worst = 0.0
for trial in range(200):
    q = int(rng.integers(1, 10))
    y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
    a, b, c, d = rng.normal(size=4) + 1j * rng.normal(size=4)
    phi = lambda z: (a * z + b) / (c * z + d)
    dphi = lambda z: (a * d - b * c) / (c * z + d) ** 2
    w = phi(y)
    for n in switching_sequences(q):
        e = exponents(n, q)
        lhs = log_R(y, n)
        rhs = log_R(w, n) + 0.5 * sum(e[i] * (np.log(abs(dphi(y[0]))) - np.log(abs(dphi(y[i])))) for i in range(1, q + 1))
        worst = max(worst, abs(lhs - rhs))
print("Lemma 1 identity, generic Moebius maps: max |log lhs - log rhs| = %.2e" % worst)

# 3. DP checks: brute force vs my DP vs code_A DP
worst_dp = 0.0
for trial in range(300):
    q = int(rng.integers(1, 12))
    tau = float(rng.choice([1.0, 0.9, 0.5, 0.2]))
    y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
    if trial % 3 == 0:
        y = y.real + 0j
    b = log_I_brute(y, tau)
    worst_dp = max(worst_dp, abs(b - log_I_dp(y, tau)), abs(b - log_I_A(y, tau)))
print("I_tau: brute force vs independent DP vs code_A DP, max discrepancy = %.2e" % worst_dp)

# 4. Lemma 2: exact per-n identity with factor prod(|y_i-p|/|y_0-p|)^{e_i}, and the inequality, for arbitrary pole p on S
worst_id, worst_ineq, worst_anti = 0.0, -np.inf, -np.inf
for trial in range(400):
    q = int(rng.integers(1, 10))
    tau = float(rng.choice([1.0, 0.7, 0.3]))
    c0 = complex(*rng.normal(size=2)); r = float(rng.uniform(0.2, 5))
    th = rng.uniform(-np.pi, np.pi, q + 1)
    if trial % 4 == 1:
        th[1:] = np.pi + th[0] + 0.05 * rng.normal(size=q)  # cluster near the antipode
    y = c0 + r * np.exp(1j * th)
    tp = rng.uniform(-np.pi, np.pi)
    p = c0 + r * np.exp(1j * tp)
    if np.min(np.abs(y - p)) < 1e-6:
        continue
    # Moebius map with pole p sending S to the real line: Cayley map
    wfun = lambda z: (z - c0) / (p - c0)
    phi = lambda z: (1j * (1 + wfun(z)) / (1 - wfun(z)))
    t = phi(y)
    assert np.max(np.abs(t.imag)) < 1e-6 * max(1, np.max(np.abs(t)))
    t = t.real + 0j
    for n in switching_sequences(q):
        e = exponents(n, q)
        rhs = log_R(t, n) + sum(e[i] * (np.log(abs(y[i] - p)) - np.log(abs(y[0] - p))) for i in range(1, q + 1))
        worst_id = max(worst_id, abs(log_R(y, n) - rhs))
    li, lt_ = log_I_brute(y, tau), log_I_brute(t, tau)
    worst_ineq = max(worst_ineq, li - lt_ - (q - 1) * np.log(2 * r / abs(y[0] - p)))
    # antipodal pole
    pa = 2 * c0 - y[0]
    if np.min(np.abs(y - pa)) > 1e-6:
        wfun2 = lambda z: (z - c0) / (pa - c0)
        t2 = (1j * (1 + wfun2(y)) / (1 - wfun2(y))).real + 0j
        worst_anti = max(worst_anti, li - log_I_brute(t2, tau))
print("Lemma 2: per-n identity max err = %.2e; max[log I(y)-log I(t)-(q-1)log(2r/|y0-p|)] = %.3e (must be <=0);"
      " antipodal max[log I(y)-log I(t)] = %.3e (must be <=0)" % (worst_id, worst_ineq, worst_anti))

# 5. golden rotation identity: direct I_1 of the configuration vs composition DP over Sudler products
phi_g = (np.sqrt(5) - 1) / 2
def comp_dp(M, alpha):
    d = np.arange(1, M + 1)
    logP = np.concatenate([[0.0], np.cumsum(np.log(np.abs(2 * np.sin(np.pi * d * alpha))))])
    F = np.zeros(M + 1)
    for k in range(1, M + 1):
        F[k] = np.min(logP[1:k + 1] + F[k - 1::-1][:k])
    return F
F = comp_dp(400, phi_g)
worst_g = 0.0
for q in [1, 2, 3, 5, 8, 13, 21, 55, 89, 144, 233, 377]:
    y = np.concatenate([[0], np.exp(2j * np.pi * phi_g * np.arange(q))])
    worst_g = max(worst_g, abs(log_I_dp(y, 1.0) - F[q - 1]))
alpha2 = np.sqrt(2) - 1
F2 = comp_dp(200, alpha2)
for q in [3, 10, 50, 150]:
    y = np.concatenate([[0], np.exp(2j * np.pi * alpha2 * np.arange(q))])
    worst_g = max(worst_g, abs(log_I_dp(y, 1.0) - F2[q - 1]))
print("Prop 7.4 identity (golden and sqrt2-1 rotations): max |direct - composition DP| = %.2e" % worst_g)
