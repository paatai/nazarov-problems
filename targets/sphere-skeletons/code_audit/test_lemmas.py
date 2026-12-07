"""Compare Newton-on-sphere critical points (method B) with fixed points of conj(R) (method A).
Checks: Lemma 3.1 (same sets), Lemma 3.2 (|R'|<1 <=> Hessian negative definite), Thm 1(a) (S-M=N-2),
Thm 4 (M<=2N-4), Lemma 3.3 (#crit<=5N-10)."""
import sys, time
import numpy as np
from crit import *

def run(N, trials, seed, ngrid=3000):
    rng = np.random.default_rng(seed)
    stats = dict(match=0, mismatch=0, cls_bad=0, ph_bad=0, maxM=0, maxC=0, Mhist={})
    for t in range(trials):
        a = random_config(N, rng)
        B = crit_newton(a, ngrid)
        A = crit_algebraic(a, rng)
        # match sets
        ok = len(A) == len(B)
        if ok:
            for x, ev in B:
                d = [np.linalg.norm(x - y) for y, _ in A]
                j = int(np.argmin(d))
                if d[j] > 1e-6:
                    ok = False; break
                r = A[j][1]
                ismax_h = ev[1] < 0
                if (r < 1) != ismax_h or (ev[0] < 0 < ev[1]) != (r > 1):
                    stats['cls_bad'] += 1
                # Lemma 3.2 quantitative: det Hess_S = (N/4)^2 (1-|R'|^2) on the sphere
                detS = ev[0] * ev[1]
                if abs(detS - (N / 4) ** 2 * (1 - r ** 2)) > 1e-6 * (1 + abs(detS)):
                    stats['cls_bad'] += 1
        stats['match' if ok else 'mismatch'] += 1
        M = sum(1 for x, ev in B if ev[1] < 0)
        S = sum(1 for x, ev in B if ev[0] < 0 < ev[1])
        if S - M != N - 2 or M + S != len(B):
            stats['ph_bad'] += 1
        stats['maxM'] = max(stats['maxM'], M)
        stats['maxC'] = max(stats['maxC'], M + S)
        stats['Mhist'][M] = stats['Mhist'].get(M, 0) + 1
    return stats

if __name__ == "__main__":
    for N, tr in [(3, 150), (4, 150), (5, 100), (6, 80), (8, 40)]:
        t0 = time.time()
        s = run(N, tr, 1000 + N)
        print(N, tr, s, "bound2N-4=", 2 * N - 4, "5N-10=", 5 * N - 10, "%.1fs" % (time.time() - t0), flush=True)
