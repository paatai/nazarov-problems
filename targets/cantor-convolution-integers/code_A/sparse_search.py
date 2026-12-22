# Curated by Paata Ivanisvili
#
# Numerical evidence (not proof): the largest terms F_3(n)F_4(n) of the L^2 series of
# Proposition 1 at large heights.  F_3(n) is small unless n has few non-zero balanced
# ternary digits (F_3(n) <= (3/4)^{#nonzero}), so the largest terms in [3^K, 3^{K+1}) are
# found among integers with few non-zero balanced ternary digits.  We enumerate all n with
# at most DMAX non-zero balanced ternary digits and top digit at position K (K <= KMAX),
# compute F_3(n) F_4(n) with exact rational reduction of the arguments, and report, for each
# K, the largest value (and the n attaining it).  Integers with more ternary digits have
# F_3(n) <= (3/4)^{DMAX+1}, so the reported maxima are exact maxima over [3^K, 3^{K+1}) only
# when they exceed (3/4)^{DMAX+1} (flagged).
#
#   F_3(n) = prod_{j>=1} cos^2(pi n / 3^j),   F_4(n) = prod_{j>=1} cos^2(3 pi n / (2*4^j)).
# Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 sparse_search.py DMAX KMAX
import sys, math, itertools, time

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 50

def F(n, b):
    # prod_{j>=1} cos^2(pi (b-1) n / (2 b^j)); exact reduction of (b-1) n mod 2 b^j
    num = (b - 1) * n
    out = 1.0
    j = 1
    while True:
        den = 2 * b ** j
        r = (num % den) / den          # float of an exact rational in [0,1)
        c = math.cos(math.pi * r)
        out *= c * c
        if out == 0.0:
            return 0.0
        if den > 1e8 * abs(num) + 10:
            break
        j += 1
    return out

t0 = time.time()
thr = 0.75 ** (DMAX + 1)
print("DMAX=%d KMAX=%d; exactness threshold (3/4)^(DMAX+1) = %.3e" % (DMAX, KMAX, thr))
best_overall = []
for K in range(1, KMAX + 1):
    best = (0.0, 0)
    # top digit at position K with sign +1; other non-zero digits at positions < K
    for d in range(0, DMAX):
        for pos in itertools.combinations(range(K), d):
            for signs in itertools.product((-1, 1), repeat=d):
                n = 3 ** K + sum(s * 3 ** e for s, e in zip(signs, pos))
                v = F(n, 3)
                if v < best[0]:
                    continue
                v *= F(n, 4)
                if v > best[0]:
                    best = (v, n)
    flag = "exact max over [3^K/2,3^K*3/2]" if best[0] > thr else "below threshold"
    print("K=%2d  n~3^K  max F3F4 = %.3e at n=%d  (bal.ternary nz=%d)  %s  (%.0fs)" %
          (K, best[0], best[1], sum(1 for _ in range(1)), flag, time.time() - t0), flush=True)
    best_overall.append((best[0], best[1], K))
best_overall.sort(reverse=True)
print("top 10:", [(f"{v:.2e}", n, K) for v, n, K in best_overall[:10]])
