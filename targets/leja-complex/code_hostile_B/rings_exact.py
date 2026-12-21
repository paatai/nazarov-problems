"""Hostile audit B, check of Lemma C-B2 and of the exact values of I_1 (constructor_B.md, sections 2 and 6).

(1) m_i decided exactly; m_i >= 2i; N_i = PF(m_i); q; D; Delta (structural formula AND brute force over all pairs
    among y_0..y_{q-1}); D/Delta = 3^L.
(2) Exact log I_1 by an independent block DP (common.log_itau_blockdp), checked against
      - brute force over all 2^(q-1) switching sequences for L = 1, 2, 3 (q = 3, 8, 21),
      - the same DP in 40-digit mpmath arithmetic for L <= 5 (bounds the float64 rounding).
    Prints the values to compare with the table of constructor_B.md section 6.
Usage: python3 rings_exact.py [Lmax]   (default 9; L = 10 takes about a minute more)
"""
import sys
import math
import time
import itertools
import numpy as np
import mpmath as mp
from common import (configuration, m_ring, PF, SF, ALPHA_MP, frac_alpha, log_itau_blockdp)


def min_sep_bruteforce(y):
    z = y[:-1]
    best = np.inf
    for k in range(len(z) - 1):
        d = np.abs(z[k + 1:] - z[k])
        best = min(best, float(d.min()))
    return best


def min_sep_structural(L, ms, Ns):
    """centre-ring1 = 3; ring-ring >= 2*3^i; within ring i: 2*3^i*min_{1<=d<N_i} |sin(pi*||d alpha||)|."""
    vals = [3.0]
    for i in range(1, L + 1):
        N = Ns[i - 1]
        if N >= 2:
            fr = np.array([frac_alpha(d) for d in range(1, N)])
            nrm = np.minimum(fr, 1.0 - fr)
            vals.append(2 * 3.0 ** i * float(np.min(np.sin(np.pi * nrm))))
        if i < L:
            vals.append(3.0 ** (i + 1) - 3.0 ** i)
    return min(vals)


def brute_force_log_I1(y):
    """All switching sequences, vectorised over bitmasks of the interior switch points 1..q-1."""
    q = len(y) - 1
    W = np.full((q + 1, q + 1), np.nan)
    for k in range(1, q + 1):
        for p in range(k):
            W[p, k] = float(np.sum(np.log(np.abs(y[k] - y[p:k]))))
    nm = 1 << (q - 1)
    masks = np.arange(nm, dtype=np.int64)
    last = np.zeros(nm, dtype=np.int64)
    cost = np.zeros(nm)
    for k in range(1, q):
        on = ((masks >> (k - 1)) & 1).astype(bool)
        cost[on] += W[last[on], k]
        last[on] = k
    cost += W[last, q]
    den = float(np.sum(np.log(np.abs(y[1:] - y[0]))))
    return float(cost.min()) - den, nm


def mp_log_I1(y_exact):
    """Block DP in mpmath; y_exact is a list of mpc points."""
    q = len(y_exact) - 1
    V = [mp.mpf(0)] + [None] * q
    for k in range(1, q + 1):
        row = [mp.log(abs(y_exact[k] - y_exact[j])) for j in range(k)]
        best = None
        acc = mp.mpf(0)
        for p in range(k - 1, -1, -1):
            acc += row[p]
            v = V[p] + acc
            if best is None or v < best:
                best = v
        V[k] = best
    den = mp.fsum(mp.log(abs(y_exact[j] - y_exact[0])) for j in range(1, q + 1))
    return V[q] - den


def exact_configuration_mp(L, ms, Ns):
    pts = [mp.mpc(0)]
    for i in range(1, L + 1):
        for a in range(Ns[i - 1]):
            th = 2 * mp.pi * (a * ALPHA_MP - mp.floor(a * ALPHA_MP))
            pts.append(mp.mpf(3) ** i * mp.expj(th))
    pts.append(mp.mpc(mp.mpf(3) ** (L + 1)))
    return pts


if __name__ == "__main__":
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    mp.mp.dps = 40
    print("(1) Lemma C-B2: m_i (exact), N_i = PF(m_i) = SF(m_i+1), separation, diameter")
    print("   i  m_i  2i  i*log3/logphi  N_i      3^i*alpha^m_i  within-ring min chord")
    for i in range(1, 13):
        m = m_ring(i)
        N = PF(m)
        assert N == SF(m + 1)
        fr = np.array([frac_alpha(d) for d in range(1, N)])
        chord = 2 * 3.0 ** i * float(np.min(np.sin(np.pi * np.minimum(fr, 1 - fr))))
        print("  %2d  %3d  %2d  %12.5f  %7d  %12.6f  %10.5f"
              % (i, m, 2 * i, i * math.log(3) / math.log((1 + 5 ** 0.5) / 2), N,
                 float(mp.mpf(3) ** i * ALPHA_MP ** m), chord))
        assert m >= 2 * i
    print()
    print("   L       q    D        Delta(struct)  Delta(brute)   D/Delta    3^L")
    for L in range(1, Lmax + 1):
        y, ms, Ns, blocks = configuration(L)
        q = len(y) - 1
        D = float(np.max(np.abs(y[1:] - y[0])))
        ds = min_sep_structural(L, ms, Ns)
        db = min_sep_bruteforce(y) if q <= 20000 else float("nan")
        print("  %2d  %6d  %9.1f  %12.9f  %12.9f  %10.3f  %7d" % (L, q, D, ds, db, D / ds, 3 ** L))
    print()

    print("(2) exact log I_1: block DP vs brute force (L<=3) vs 40-digit mpmath DP (L<=5)")
    for L in range(1, 4):
        y, ms, Ns, blocks = configuration(L)
        dp = log_itau_blockdp(y)
        bf, nseq = brute_force_log_I1(y)
        print("  L=%d q=%2d  DP=%.12f  brute(%d seqs)=%.12f  |diff|=%.1e" % (L, len(y) - 1, dp, nseq, bf, abs(dp - bf)))
    for L in range(1, 6):
        y, ms, Ns, blocks = configuration(L)
        dp = log_itau_blockdp(y)
        t0 = time.time()
        ym = exact_configuration_mp(L, ms, Ns)
        v = mp_log_I1(ym)
        print("  L=%d q=%3d  float DP=%.12f  mpmath DP=%s  |diff|=%.1e  (%.1fs)"
              % (L, len(y) - 1, dp, mp.nstr(v, 15), abs(dp - float(v)), time.time() - t0))
    print()
    print("   L       q    D/Delta  exact log I_1   logI_1/log(D/Delta)  logI_1/L^2   time")
    for L in range(1, Lmax + 1):
        y, ms, Ns, blocks = configuration(L)
        t0 = time.time()
        v = log_itau_blockdp(y)
        print("  %2d  %6d  %7d  %13.4f  %18.4f  %11.4f  %6.1fs"
              % (L, len(y) - 1, 3 ** L, v, v / (L * math.log(3)), v / L ** 2, time.time() - t0), flush=True)
