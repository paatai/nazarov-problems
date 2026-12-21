#!/usr/bin/env python3
"""Hostile audit A: Lemmas 6.1-6.3 (small-ball exponents), every intermediate inequality and the exact exponent
Phi = log 2 + 4(K+1) + 2 sum_{k<=K} log(1/delta_k) of Lemma 6.1, for every N in [100, 2000] and sparse larger N,
with exact log-factorials (lgamma) and log-sum-exp for the tail conditions.  Independent of code_A.
Run:  nice -n 10 python3 smallball_check.py > smallball_check.txt
"""
import math

import numpy as np

NMAX = 100000
KMAX = 3 * NMAX + 500
LF = np.array([math.lgamma(k + 1.0) for k in range(KMAX + 1)])  # log k!
CLF = np.cumsum(LF)  # sum_{j<=k} log j!


def logsumexp(a):
    m = np.max(a)
    return m + math.log(np.sum(np.exp(a - m)))


def tail_log(logrho, K, extra=400):
    """log sum_{k>K} rho^k/sqrt(k!) (terms decay superexponentially beyond K; 'extra' terms suffice)."""
    k = np.arange(K + 1, K + 1 + extra)
    return logsumexp(k * logrho - 0.5 * LF[k])


def lemma62(N):
    out = {}
    lN = math.log(N)
    logeta = -(N * math.log(4) + math.log(100 * N) + 0.5 * LF[N])  # eta = 4^-N/(100 N sqrt(N!))
    target = math.log(16 * math.pi) - 2 * logeta  # log(16 pi/eta^2)
    K = N
    while LF[K + 1] < target:
        K += 1
    Delta = target - LF[N]
    out["Delta <= 3N"] = (Delta, 3 * N)
    out["K+1 <= N+1+Delta/log(N+1)"] = (K + 1, N + 1 + Delta / math.log(N + 1))
    out["K+1 <= N+1+3N/logN <= 1.662N"] = (N + 1 + 3 * N / lN, 1.662 * N)
    Lam = math.log(2 * (K + 1)) - logeta
    out["Lambda <= N logN/2 + 1.06N"] = (Lam, 0.5 * N * lN + 1.06 * N)
    out["2(K+1)Lambda <= N^2 logN + 6.57N^2"] = (2 * (K + 1) * Lam, N * N * lN + 6.57 * N * N)
    out["sum_{k<=K} log k! >= N^2 logN/2 - 0.76N^2"] = (-CLF[K], -(0.5 * N * N * lN - 0.76 * N * N))  # as lhs<=rhs
    out["log2 + 4(K+1) <= 0.07N^2"] = (math.log(2) + 4 * (K + 1), 0.07 * N * N)
    # tail condition (rho1 = 1)
    out["tail <= eta/(2 sqrt pi)"] = (tail_log(0.0, K), logeta - math.log(2 * math.sqrt(math.pi)))
    # exact Phi
    k = np.arange(0, K + 1)
    logdelta = np.minimum(0.0, logeta + 0.5 * LF[k] - math.log(2 * (K + 1)))
    Phi = math.log(2) + 4 * (K + 1) - 2 * np.sum(logdelta)
    out["Phi <= N^2 logN/2 + 7.4N^2"] = (Phi, 0.5 * N * N * lN + 7.4 * N * N)
    out["delta_k < 1 for all k <= K"] = (float(np.max(logeta + 0.5 * LF[k] - math.log(2 * (K + 1)))), 0.0)
    return out, (Phi - 0.5 * N * N * lN) / N**2, K


def lemma63(N):
    out = {}
    R = math.sqrt(N) / 3
    rho1 = R + 0.5
    K = 3 * N
    out["|c0| = R^N/sqrt(N!) <= 1"] = (N * math.log(R) - 0.5 * LF[N], 0.0)
    logeta = N * math.log(R / 2) - math.log(100 * N) - 0.5 * LF[N]
    out["eta <= 1"] = (logeta, 0.0)
    out["rho1^2 <= 0.147N"] = (rho1**2, 0.147 * N)
    out["log(1/eta) <= 1.43N"] = (-logeta, 1.43 * N)
    out["rho1^2/(K+2) <= 0.05"] = (rho1**2 / (K + 2), 0.05)
    out["(1/2)(K+1)(log(rho1^2/(K+1))+1) <= -1.008(K+1)  [actual rho1]"] = (
        0.5 * (K + 1) * (math.log(rho1**2 / (K + 1)) + 1), -1.008 * (K + 1))
    out["... <= -3.02N"] = (0.5 * (K + 1) * (math.log(rho1**2 / (K + 1)) + 1), -3.02 * N)
    out["tail <= eta/(2 sqrt pi)"] = (tail_log(math.log(rho1), K), logeta - math.log(2 * math.sqrt(math.pi)))
    k = np.arange(0, K + 1)
    term = math.log(2 * (K + 1)) - logeta + k * math.log(rho1) - 0.5 * LF[k]
    logidelta = np.maximum(0.0, term)
    out["max_k log(1/delta_k) <= 1.57N"] = (float(np.max(logidelta)), 1.57 * N)
    out["max_k (k log rho1 - log k!/2) <= rho1^2/2"] = (float(np.max(k * math.log(rho1) - 0.5 * LF[k])), rho1**2 / 2)
    out["log(6N+2) <= 0.065N"] = (math.log(6 * N + 2), 0.065 * N)
    Phi = math.log(2) + 4 * (K + 1) + 2 * float(np.sum(logidelta))
    out["Phi <= 9.6N^2"] = (Phi, 9.6 * N * N)
    return out, Phi / N**2


if __name__ == "__main__":
    Ns = list(range(100, 2001)) + [2500, 3000, 5000, 10000, 30000, 100000]
    worst62, worst63, fails = {}, {}, []
    phi62, phi63 = {}, {}
    for N in Ns:
        o62, r62, K = lemma62(N)
        o63, r63 = lemma63(N)
        phi62[N], phi63[N] = r62, r63
        for name, (l, r) in o62.items():
            margin = r - l
            if margin < 0:
                fails.append(("6.2", N, name, l, r))
            if name not in worst62 or margin < worst62[name][0]:
                worst62[name] = (margin, N, l, r)
        for name, (l, r) in o63.items():
            margin = r - l
            if margin < 0:
                fails.append(("6.3", N, name, l, r))
            if name not in worst63 or margin < worst63[name][0]:
                worst63[name] = (margin, N, l, r)
    print("Lemma 6.2 (R = 1/2): smallest margin (rhs - lhs) over N in [100,2000] and sparse N up to 1e5")
    for name, (s, N, l, r) in worst62.items():
        print("  %-48s margin %12.5g at N=%6d  (lhs %.6g, rhs %.6g)" % (name, s, N, l, r))
    print("\nLemma 6.3 (R = sqrt(N)/3):")
    for name, (s, N, l, r) in worst63.items():
        print("  %-62s margin %12.5g at N=%6d  (lhs %.6g, rhs %.6g)" % (name, s, N, l, r))
    print("\nexact exponents:  (Phi_6.2 - N^2 logN/2)/N^2  and  Phi_6.3/N^2")
    for N in (100, 101, 128, 200, 500, 1000, 2000, 5000, 10000, 100000):
        print("  N=%6d   %.4f   %.4f" % (N, phi62[N], phi63[N]))
    print("\nmonotone decreasing in N on [100,2000]:  6.2: %s   6.3: %s" % (
        all(phi62[n + 1] <= phi62[n] + 1e-12 for n in range(100, 2000)),
        all(phi63[n + 1] <= phi63[n] + 1e-12 for n in range(100, 2000))))
    print("\nFAILURES (lhs > rhs):", len(fails))
    for f in fails[:40]:
        print("  ", f)
