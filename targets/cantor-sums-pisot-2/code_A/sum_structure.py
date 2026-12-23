# Curated by Paata Ivanisvili
#
# Evidence only: outer approximations of S = C_a + lam*C_b at levels (n, m):
# C_a is contained in the union of 2^n intervals of length a^n, C_b in 2^m intervals of length b^m,
# so S is contained in the union of the 2^{n+m} sums (gaps of this union are gaps of S).
# Reports the measure of the outer approximation, the number of gaps and the longest gap-free
# interval.  a, b, lam given as floats.  Run: nice -n 10 python3 sum_structure.py a b lam n m
import sys
import numpy as np

a = float(eval(sys.argv[1])); b = float(eval(sys.argv[2])); lam = float(eval(sys.argv[3]))
n = int(sys.argv[4]); m = int(sys.argv[5])

def left_ends(r, k):
    pts = np.zeros(1)
    for j in range(k):
        pts = np.concatenate([pts, pts + (1 - r) * r ** j])
    return pts

A = left_ends(a, n); Bp = left_ends(b, m) * lam
la = a ** n; lb = b ** m * lam
L = (A[:, None] + Bp[None, :]).ravel()
L.sort()
R = L + la + lb
# merge
starts = [L[0]]; ends = [R[0]]
cur_e = R[0]
gaps = []
best_run = 0.0; run_start = L[0]
idx_breaks = np.where(L[1:] > np.maximum.accumulate(R)[:-1])[0]
runs_start = np.concatenate([[L[0]], L[idx_breaks + 1]])
runs_end = np.concatenate([np.maximum.accumulate(R)[idx_breaks], [R.max()]])
lens = runs_end - runs_start
meas = lens.sum()
print("a=%.6f b=%.6f lam=%.6f n=%d m=%d: components=%d measure=%.6f (hull %.4f) longest component=%.6f at [%.6f,%.6f]" %
      (a, b, lam, n, m, len(lens), meas, R.max() - L[0], lens.max(), runs_start[lens.argmax()], runs_end[lens.argmax()]))
gl = runs_start[1:] - runs_end[:-1]
print("   number of gaps=%d, largest gaps:" % len(gl), np.sort(gl)[::-1][:5])
