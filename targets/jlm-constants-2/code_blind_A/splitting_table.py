# Runs splitting.c for a list of (r,N), compares with the explicit bounds of bounds.py, with S_r(N)
# and with the predicted mechanism, and checks the zero counts of final samples by companion eigenvalues.
# One process at a time.  usage: python3 splitting_table.py
import subprocess
import sys
import time
import numpy as np
from scipy.special import gammaln
from bounds import S, lb_point, ub_tail

subprocess.run("gcc -O3 -march=native -ffast-math -o /tmp/splitting_A splitting.c -lm", shell=True, check=True)


def eig_check(z, r, N):
    D, good = z.shape[1], 0
    for x in z:
        C = np.zeros((D - 1, D - 1), complex)
        i = np.arange(D - 2)
        C[i + 1, i] = np.sqrt(i + 1)
        C[:, -1] -= np.sqrt(D - 1) * x[:-1] / x[-1]
        n = np.sum(np.abs(np.linalg.eigvals(C)) < r)
        good += n >= N if N > r * r else n <= N
    return good / len(z)


P, steps, reps = 600, 20, 2
cases = [(2.0, [0, 14]), (3.0, [0, 3, 18, 22]), (4.0, [4, 8, 28, 32]), (6.0, [18, 54]), (6.0, [60]), (8.0, [88])]
print("MC = mean of %d runs with %d particles, %d sweeps per level" % (reps, P, steps))
print("  r   N    X |      MC (spread)  | LB(point)  UB(tail) |      -S   -r^4 Z | MC/(-S) | (-MC-S)/m   m | mechanism | eig | time")
for r, Ns in cases:
    for N in Ns:
        t0 = time.time()
        res = []
        for i in range(reps):
            o = subprocess.run(["nice", "-n", "0", "/tmp/splitting_A", str(r), str(N), str(P), str(steps), str(1000 * i + N), "/tmp/splitting_A.bin"], capture_output=True, text=True, check=True).stdout.split()
            res.append((float(o[0]), np.array(o[2:], float)))
        est = np.array([x[0] for x in res])
        prof = np.mean([x[1] for x in res], axis=0)
        D = len(prof)
        k = np.arange(D)
        lb = 2 * k * np.log(r) - gammaln(k + 1)
        W = np.where(lb > lb[N])[0]
        m, s = len(W), S(r, N)
        x = N / r**2
        psi = 1.0 if N == 0 else x * np.log(x) - x + 1
        g = np.linspace(0, 12 + 3 * x, 2000001)[1:]
        Z = np.maximum(psi - (g * np.log(g) - g + 1), 0).sum() * (g[1] - g[0])
        mech = np.mean(np.log(prof[W]) + (lb - lb[N])[W])  # mean of log(E|zeta_k|^2 / (b_N^2/b_k^2)) over suppressed k
        z = np.fromfile("/tmp/splitting_A.bin", complex).reshape(-1, D)
        L, Up = lb_point(r, N), ub_tail(r, N)[0]
        assert L <= est.mean() <= Up
        print("%4g %3d %+4d | %8.2f (%5.2f)  | %8.2f  %8.2f | %8.2f %8.2f | %6.3f  | %6.3f   %3d  | %6.2f    | %.2f | %.0fs" % (r, N, N - r * r, est.mean(), np.ptp(est), L, Up, -s, -(r**4) * Z, est.mean() / -s, (-est.mean() - s) / m, m, mech, eig_check(z, r, N), time.time() - t0))
        sys.stdout.flush()
