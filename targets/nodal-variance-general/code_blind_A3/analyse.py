# Reads the output of simulate.py (files sim_<seed>.npz, seed >= 1, in the directory given as first argument).
# For each side R, level and type it prints: number of squares, mean/R^2, V_R/R^2, Var N_R/R^2,
# c = Cov(N_R, int F)/V_R, the residual variance (Var N_R - c^2 V_R)/R^2, skewness and excess kurtosis of N_R.
# Standard errors (in brackets): the squares of one torus are dependent, so groups of tori are the units (block jackknife, 40 groups).
# Last block: Proposition 7.1 says nu(1) - nu(0) = - integral of c over (0,1); the integral is taken with Simpson's rule at 0, 1/2, 1.
import sys, glob
import numpy as np

files = sorted(glob.glob(sys.argv[1] + '/sim_[1-9]*.npz'))
n, h, G = 1024, 0.4, 40
data = [np.load(f) for f in files]


def stats(N, I, R):
    N = N - N.mean()
    I = I - I.mean()
    A = (R * h) ** 2
    V, v = np.mean(I ** 2), np.mean(N ** 2)
    c = np.mean(N * I) / V
    return np.array([V / A, v / A, c, (v - c * c * V) / A, np.mean(N ** 3) / v ** 1.5, np.mean(N ** 4) / v ** 2 - 3])


print('files:', len(files))
res = {}
for l in ('0', '0.5', '1'):
    for s in ('ES', 'LS'):
        print('level %s, %s' % (l, s))
        for R in (64, 128, 256):
            per = (n // R) ** 2
            N = np.concatenate([d['N_%d_%s_%s' % (R, l, s)] for d in data]).astype(float).reshape(-1, per)
            I = np.concatenate([d['I_%d' % R] for d in data]).reshape(-1, per)
            T = len(N) // G * G
            est = stats(N.ravel(), I.ravel(), R)
            gN, gI = N[:T].reshape(G, -1), I[:T].reshape(G, -1)
            jk = np.array([stats(np.delete(gN, g, 0).ravel(), np.delete(gI, g, 0).ravel(), R) for g in range(G)])
            se = np.sqrt((G - 1) * np.mean((jk - jk.mean(0)) ** 2, 0))
            mean = N.mean() / (R * h) ** 2
            res[l, s, R] = mean, est[2]
            print('  R=%5.1f squares %6d mean/R^2 %.5f | V/R^2 %5.2f(%.2f) Var/R^2 %.5f(%.5f) c %+.5f(%.5f) resid/R^2 %.5f(%.5f) skew %+.3f(%.3f) kurt %+.3f(%.3f)'
                  % ((R * h, N.size, mean) + tuple(np.column_stack([est, se]).ravel())))
print('Proposition 7.1: mean(level 1) - mean(level 0) against -(c(0) + 4 c(1/2) + c(1))/6')
for s in ('ES', 'LS'):
    for R in (64, 128, 256):
        print('  %s R=%5.1f  %.5f  %.5f' % (s, R * h, res['1', s, R][0] - res['0', s, R][0],
                                            -(res['0', s, R][1] + 4 * res['0.5', s, R][1] + res['1', s, R][1]) / 6))
