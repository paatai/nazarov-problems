"""Hostile-audit utilities (independent of code_A/).

R_n(y) for an explicit switching sequence, I_tau by brute force over all 2^(q-1) switching sequences,
and an independent O(q^2) dynamic programme written from the definition (cross-checked against brute force).
Single-threaded numpy / pure python.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import itertools
import numpy as np


def switching_sequences(q):
    """All 0=n_0<n_1<...<n_m=q as tuples."""
    inner = range(1, q)
    for r in range(0, q):
        for c in itertools.combinations(inner, r):
            yield (0,) + c + (q,)


def log_R(y, n):
    """log of the AN ratio R_n(y) (numerator: blocks [n_l, n_{l+1}) with reference y_{n_{l+1}})."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    num = 0.0
    for l in range(len(n) - 1):
        ref = y[n[l + 1]]
        for j in range(n[l], n[l + 1]):
            num += np.log(abs(ref - y[j]))
    den = np.sum(np.log(np.abs(y[0] - y[1:q + 1])))
    return num - den


def log_I_brute(y, tau=1.0):
    q = len(y) - 1
    best = np.inf
    for n in switching_sequences(q):
        m = len(n) - 1
        best = min(best, m * np.log(1.0 / tau) + log_R(y, n))
    return best


def log_I_dp(y, tau=1.0):
    """Independent DP. Process j = q-1 down to 0; state = index s of the current reference point.
    G[s] = min cost of factors j' > j already processed (incl. switch costs) given reference y_s is active
    when subtracting y_j.  Start: only s=q active before j=q-1."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    lt = np.log(1.0 / tau)
    INF = np.inf
    # cost[s] = best cost so far with current reference s (reference that will subtract the next y_j)
    cost = {q: 0.0}
    for j in range(q - 1, -1, -1):
        new = {}
        for s, c in cost.items():
            val = c + np.log(abs(y[s] - y[j]))
            # keep s for j-1
            if val < new.get(s, INF):
                new[s] = val
            # switch to j for j-1 (only meaningful if j >= 1)
            if j >= 1:
                v2 = val + lt
                if v2 < new.get(j, INF):
                    new[j] = v2
        cost = new
    best = min(cost.values())
    return best + lt - np.sum(np.log(np.abs(y[0] - y[1:])))


def exponents(n, q):
    """e_i (i=1..q) as claimed in Lemma 1 of constructor_A."""
    e = np.zeros(q + 1, dtype=int)
    m = len(n) - 1
    for l in range(1, m):
        e[n[l]] = n[l] - n[l - 1]
    e[q] += n[m] - n[m - 1] - 1
    return e


def exponents_by_count(n, q):
    """mu_N(i) - mu_D(i) obtained by literally counting occurrences."""
    muN = np.zeros(q + 1, dtype=int)
    muD = np.zeros(q + 1, dtype=int)
    for l in range(len(n) - 1):
        for j in range(n[l], n[l + 1]):
            muN[n[l + 1]] += 1
            muN[j] += 1
    for j in range(1, q + 1):
        muD[0] += 1
        muD[j] += 1
    return muN - muD
