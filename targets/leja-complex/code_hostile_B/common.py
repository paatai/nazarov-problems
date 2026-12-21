"""Shared helpers for the hostile audit B of constructor_B.md (concentric golden rings).

Written independently of code_B/.  Conventions:
  * alpha = (sqrt5 - 1)/2.
  * Paper's Fibonacci numbers (main.tex, before eq:H): PF(1)=1, PF(2)=2, PF(k+1)=PF(k)+PF(k-1).
    Constructor B's F'_m equals PF(m).  Standard Fibonacci: SF(1)=SF(2)=1, so PF(m) = SF(m+1).
  * Ring i (1<=i<=L) has radius 3^i and N_i = PF(m_i) points 3^i exp(2 pi i a alpha), a = 0..N_i-1,
    with m_i = largest m such that 3^i alpha^m >= 1 (decided in exact big-integer / mpmath arithmetic).
  * Fractional parts {a alpha} are computed exactly from a 256-bit integer approximation of alpha,
    so the point positions carry only float64 rounding (no accumulated phase error).
"""
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 60
ALPHA_MP = (mp.sqrt(5) - 1) / 2
PHI_MP = (1 + mp.sqrt(5)) / 2
ALPHA = float(ALPHA_MP)
_BITS = 256
_A_INT = int(mp.floor(ALPHA_MP * mp.mpf(2) ** _BITS))


def PF(k):
    """Paper's Fibonacci numbers: PF(1)=1, PF(2)=2."""
    a, b = 1, 2
    if k == 1:
        return 1
    for _ in range(k - 2):
        a, b = b, a + b
    return b


def SF(k):
    """Standard Fibonacci numbers: SF(1)=SF(2)=1."""
    a, b = 1, 1
    for _ in range(k - 1):
        a, b = b, a + b
    return a


def zeck(n):
    """Zeckendorf length (greedy), indexing-independent."""
    if n == 0:
        return 0
    fs = [1, 2]
    while fs[-1] <= n:
        fs.append(fs[-1] + fs[-2])
    c = 0
    for f in reversed(fs):
        if f <= n:
            n -= f
            c += 1
    return c


def m_ring(i):
    """Largest m with 3^i alpha^m >= 1, decided exactly: 3^i alpha^m >= 1 <=> 3^i >= phi^m."""
    m = 0
    while mp.mpf(3) ** i >= PHI_MP ** (m + 1):
        m += 1
    # sanity in exact terms: 3^i >= phi^m and 3^i < phi^(m+1)
    assert mp.mpf(3) ** i >= PHI_MP ** m and mp.mpf(3) ** i < PHI_MP ** (m + 1)
    return m


def frac_alpha(a):
    """{a*alpha} as a float, exact up to the final float64 rounding."""
    r = (a * _A_INT) % (1 << _BITS)
    return (r >> (_BITS - 60)) / float(1 << 60)


def ring_points(i, N):
    fr = np.array([frac_alpha(a) for a in range(N)])
    return (3.0 ** i) * np.exp(2j * np.pi * fr)


def configuration(L):
    """Returns (y, ms, Ns, blocks) where blocks[i-1] = (start, stop) index range of ring i in y."""
    ms = [m_ring(i) for i in range(1, L + 1)]
    Ns = [PF(m) for m in ms]
    pts = [np.array([0.0 + 0.0j])]
    blocks = []
    pos = 1
    for i in range(1, L + 1):
        pts.append(ring_points(i, Ns[i - 1]))
        blocks.append((pos, pos + Ns[i - 1]))
        pos += Ns[i - 1]
    pts.append(np.array([3.0 ** (L + 1) + 0.0j]))
    y = np.concatenate(pts)
    return y, ms, Ns, blocks


def log_sudler_table(nmax):
    """log P_l(alpha), l = 0..nmax, with exact fractional parts."""
    fr = np.array([frac_alpha(d) for d in range(1, nmax + 1)])
    v = np.log(np.abs(2.0 * np.sin(np.pi * fr)))
    return np.concatenate([[0.0], np.cumsum(v)])


def log_f_table(nmax, logP):
    """log f_alpha(M), M = 0..nmax: min over compositions of M of sum log P_{l_k} (min-plus DP)."""
    lf = np.full(nmax + 1, np.inf)
    lf[0] = 0.0
    for M in range(1, nmax + 1):
        # parts l = 1..M  ->  lf[M-l] + logP[l]
        lf[M] = np.min(lf[M - 1::-1] + logP[1:M + 1])
    return lf


def log_g(N, lf):
    e = np.arange(1, N + 1)
    return float(np.min(lf[N - e] + e * math.log(2.0)))


def log_itau_blockdp(y, tau=1.0, return_path=False):
    """Exact log I_tau by a DP over switching points (independent of code_B/itau.py, which runs over
    'sigma' states).  V[k] = min over switching sequences 0=n_0<...<n_l=k of
    sum_l [ log(1/tau) + sum_{n_l<=j<n_{l+1}} log|y_{n_{l+1}} - y_j| ].
    I_tau = V[q] - sum_{j>=1} log|y_0 - y_j|."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    c = math.log(1.0 / tau)
    V = np.empty(q + 1)
    V[0] = 0.0
    arg = np.zeros(q + 1, dtype=np.int64)
    for k in range(1, q + 1):
        row = np.log(np.abs(y[k] - y[:k]))
        S = np.cumsum(row[::-1])[::-1]          # S[p] = sum_{j=p}^{k-1} row[j]
        tot = V[:k] + S
        p = int(np.argmin(tot))
        V[k] = tot[p] + c
        arg[k] = p
    den = float(np.sum(np.log(np.abs(y[1:] - y[0]))))
    val = V[q] - den
    if not return_path:
        return val
    path = [q]
    while path[-1] != 0:
        path.append(int(arg[path[-1]]))
    return val, path[::-1]


def log_R(y, n, tau=1.0):
    """log of tau^{-m} R_n(y) evaluated directly from the definition eq:Itau."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    num = 0.0
    for l in range(len(n) - 1):
        a, b = n[l], n[l + 1]
        num += float(np.sum(np.log(np.abs(y[b] - y[a:b]))))
    den = float(np.sum(np.log(np.abs(y[1:] - y[0]))))
    return num - den + (len(n) - 1) * math.log(1.0 / tau)
