"""Hostile audit C (blind_reconstruction_B.md): shared helpers, written independently of code_blind_B/.

I_tau(y_0..y_q) = min over switching sequences 0 = n_0 < ... < n_m = q of tau^{-m} R_n(y), with
R_n(y) = prod_l prod_{n_l <= j < n_{l+1}} |y_{n_{l+1}} - y_j| / prod_{j>=1} |y_0 - y_j|   (main.tex, eq:Itau).

Block dynamic program: V[0] = 0, V[k] = min_{p<k} V[p] + log(1/tau) + sum_{j=p}^{k-1} log|y_k - y_j|,
log I_tau = V[q] - sum_{j>=1} log|y_0 - y_j|.
"""
import itertools
import math
import numpy as np
import mpmath as mp


def log_itau(y, tau=1.0, return_seq=False):
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    V = np.full(q + 1, np.inf)
    V[0] = 0.0
    arg = np.zeros(q + 1, dtype=np.int64)
    lt = math.log(1.0 / tau)
    for k in range(1, q + 1):
        row = np.log(np.abs(y[k] - y[:k]))
        S = np.cumsum(row[::-1])[::-1]
        tot = V[:k] + S + lt
        p = int(np.argmin(tot))
        V[k] = tot[p]
        arg[k] = p
    val = V[q] - float(np.sum(np.log(np.abs(y[1:] - y[0]))))
    if not return_seq:
        return val
    seq = [q]
    while seq[-1] != 0:
        seq.append(int(arg[seq[-1]]))
    return val, seq[::-1]


def log_R(y, n, tau=1.0):
    y = np.asarray(y, dtype=complex)
    v = (len(n) - 1) * math.log(1.0 / tau)
    for l in range(len(n) - 1):
        v += float(np.sum(np.log(np.abs(y[n[l + 1]] - y[n[l]:n[l + 1]]))))
    return v - float(np.sum(np.log(np.abs(y[1:] - y[0]))))


def log_itau_brute(y, tau=1.0):
    q = len(y) - 1
    best = np.inf
    for r in range(q):
        for S in itertools.combinations(range(1, q), r):
            best = min(best, log_R(y, (0,) + S + (q,), tau))
    return best


def log_itau_mp(y, tau=1, dps=40):
    """The same dynamic program in multiprecision; y given as mpmath complex numbers."""
    with mp.workdps(dps):
        q = len(y) - 1
        lt = mp.log(1 / mp.mpf(tau))
        V = [mp.mpf(0)] + [None] * q
        for k in range(1, q + 1):
            best, S = None, mp.mpf(0)
            for p in range(k - 1, -1, -1):
                S += mp.log(abs(y[k] - y[p]))
                c = V[p] + S + lt
                if best is None or c < best:
                    best = c
            V[k] = best
        return V[q] - mp.fsum(mp.log(abs(y[j] - y[0])) for j in range(1, q + 1))


def s2(k):
    return bin(k).count("1")


def phi2(k):
    """Bit reversal: k = sum b_i 2^i  ->  sum b_i 2^{-i-1}  (a dyadic rational, exact in floating point)."""
    x, w = 0.0, 0.5
    while k:
        if k & 1:
            x += w
        k >>= 1
        w /= 2
    return x


def v_binary(K):
    """v_0..v_{K-1}: the bit-reversal Leja sequence of the unit circle started at 1."""
    ph = np.array([phi2(k) for k in range(K)])
    return np.exp(2j * np.pi * ph)


def v_binary_mp(K, dps=40):
    with mp.workdps(dps):
        return [mp.expjpi(2 * mp.mpf(phi2(k))) for k in range(K)]


def binary_block(q):
    """beta^{(q)} = (0, v_0, ..., v_{q-1})."""
    return np.concatenate([[0.0], v_binary(q)])


def stack(w, L, lam):
    """Y_{L,lam}(w): y_0 = 0, then level k = 1..L carries r_k w_1..w_N with r_k = lam^{k-L}."""
    w = np.asarray(w, dtype=complex)
    N = len(w) - 1
    ys = [0.0 + 0.0j]
    for k in range(1, L + 1):
        ys.extend(list(lam ** (k - L) * w[1:]))
    return np.array(ys), N


def min_sep(y, upto):
    """min |y_i - y_j| over 0 <= i < j <= upto."""
    z = y[: upto + 1]
    best = np.inf
    for i in range(len(z) - 1):
        best = min(best, float(np.min(np.abs(z[i + 1:] - z[i]))))
    return best
