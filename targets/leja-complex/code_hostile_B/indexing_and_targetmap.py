"""Hostile audit B: Fibonacci indexing (Lemma C-B2, Lemma C-B4) and the target-map reformulation (1).

(1) ||SF(k) alpha|| = alpha^k for k >= 2 (standard indexing), false for k = 1; in the paper's indexing
    ||PF(k) alpha|| = alpha^(k+1).
(2) min_{1<=d<SF(m+1)} ||d alpha|| is attained exactly at d = SF(m) (m >= 2): brute force.
(3) z(PF(m) - 1) versus floor(m/2) (paper, proof of prop:unbounded, paper indexing) and versus
    floor((m+1)/2) (constructor_B.md section 4, which writes z(F'_m - 1) = z(F_{m+1} - 1) = floor((m+1)/2)).
(4) The crude bound z(n) <= log_phi(n)/2 + 1 (n >= 1), which implies the constructor's z(e-1) <= log_phi(e) + 1.
(5) B(PF(m)) = min_{1<=e<=N} [z(N-e) log rho + e log 2] versus the proof's lower bound, for rho = 1.13, P_1.
(6) Target maps: switching sequences <-> non-decreasing t with t(j) > j AND t(j) = min(image(t) cap (j, q]).
    Counts for small q, and a configuration where the minimum over ALL non-decreasing t with t(j) > j is
    strictly smaller than I_1.
"""
import math
import itertools
import numpy as np
import mpmath as mp
from common import PF, SF, zeck, ALPHA_MP, PHI_MP, frac_alpha, log_sudler_table

mp.mp.dps = 50


def nrm(x):
    x = x - mp.floor(x)
    return min(x, 1 - x)


if __name__ == "__main__":
    print("(1) ||F alpha|| identities")
    bad = []
    for k in range(1, 40):
        if abs(nrm(SF(k) * ALPHA_MP) - ALPHA_MP ** k) > mp.mpf(10) ** -40:
            bad.append(k)
    print("   standard: ||SF(k) alpha|| = alpha^k fails exactly for k in", bad, "(k <= 39)")
    bad = [k for k in range(1, 39) if abs(nrm(PF(k) * ALPHA_MP) - ALPHA_MP ** (k + 1)) > mp.mpf(10) ** -40]
    print("   paper:    ||PF(k) alpha|| = alpha^(k+1) fails for k in", bad, "(k <= 38)")

    print("(2) argmin_{1<=d<SF(m+1)} ||d alpha||  (should be d = SF(m), unique)")
    ok = True
    for m in range(2, 26):
        top = SF(m + 1)
        fr = np.array([frac_alpha(d) for d in range(1, top)])
        v = np.minimum(fr, 1 - fr)
        d = int(np.argmin(v)) + 1
        second = np.partition(v, 1)[1] if len(v) > 1 else np.inf
        ok &= (d == SF(m)) and (second > v[d - 1] * (1 + 1e-9))
    print("   m = 2..25:", "OK" if ok else "FAILED")

    print("(3) z(PF(m)-1): paper floor(m/2) vs constructor floor((m+1)/2)")
    rows = []
    for m in range(1, 31):
        z = zeck(PF(m) - 1)
        rows.append((m, PF(m) - 1, z, m // 2, (m + 1) // 2))
    mism_paper = [r[0] for r in rows if r[2] != r[3]]
    mism_constr = [r[0] for r in rows if r[2] != r[4]]
    print("   m  PF(m)-1  z  floor(m/2)  floor((m+1)/2)")
    for r in rows[:9]:
        print("  %2d  %6d  %2d  %6d  %8d" % r)
    print("   m in 1..30 where z != floor(m/2):", mism_paper)
    print("   m in 1..30 where z != floor((m+1)/2):", mism_constr)

    print("(4) z(n) <= log_phi(n)/2 + 1 for 1 <= n <= 200000:",
          all(zeck(n) <= math.log(n) / math.log((1 + 5 ** 0.5) / 2) / 2 + 1 + 1e-12 for n in range(1, 200001)))

    print("(5) B(PF(m)) = min_e [z(N-e) log rho + e log 2] vs the proof's bound (floor(m/2) - m/4 - 1) log rho")
    logP = log_sudler_table(2)
    for rho in (1.13, math.exp(logP[1])):
        lr = math.log(rho)
        print("   rho = %.4f" % rho)
        print("    m      N   B(N)    argmin e   B/m    proof bound   (m/4-2)log rho")
        for m in (4, 8, 12, 16, 20, 24, 28):
            N = PF(m)
            best, arg = np.inf, None
            for e in range(1, min(N, 60) + 1):     # e log 2 > B for e beyond ~m, see bound below
                v = zeck(N - e) * lr + e * math.log(2)
                if v < best:
                    best, arg = v, e
            assert best <= (m // 2) * lr + math.log(2) + 1e-12
            print("   %2d %7d %7.4f %6d %9.4f %10.4f %12.4f"
                  % (m, N, best, arg, best / m, (m // 2 - m / 4 - 1) * lr, (m / 4 - 2) * lr))

    print("(6) target maps")
    for q in range(1, 8):
        allt, real = 0, 0
        for t in itertools.product(*[range(j + 1, q + 1) for j in range(q)]):
            if any(t[j] > t[j + 1] for j in range(q - 1)):
                continue
            allt += 1
            img = sorted(set(t))
            if all(t[j] == min(s for s in img if s > j) for j in range(q)):
                real += 1
        print("   q=%d: switching sequences 2^(q-1)=%3d; non-decreasing t with t(j)>j: %4d; of these satisfying "
              "t(j)=min(image cap (j,q]): %3d" % (q, 2 ** (q - 1), allt, real))
    y = np.array([0.0, 10.0, 1.0, 10.5], dtype=complex)
    q = 3
    den = np.prod(np.abs(y[1:] - y[0]))
    best_sw, best_all, arg_all = np.inf, np.inf, None
    for r in range(q):
        for S in itertools.combinations(range(1, q), r):
            n = (0,) + S + (q,)
            num = np.prod([abs(y[n[l + 1]] - y[j]) for l in range(len(n) - 1) for j in range(n[l], n[l + 1])])
            best_sw = min(best_sw, num / den)
    for t in itertools.product(*[range(j + 1, q + 1) for j in range(q)]):
        if any(t[j] > t[j + 1] for j in range(q - 1)):
            continue
        v = np.prod([abs(y[t[j]] - y[j]) for j in range(q)]) / den
        if v < best_all:
            best_all, arg_all = v, t
    print("   y = (0, 10, 1, 10.5):  I_1 (switching sequences) = %.6f ;  min over all non-decreasing t with "
          "t(j)>j = %.6f at t = %s (not a switching sequence)" % (best_sw, best_all, arg_all))
