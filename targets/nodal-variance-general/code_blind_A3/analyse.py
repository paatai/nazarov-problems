# Reads the output of simulate.py (files sim_<seed>.npz in the directory given as first argument).
# For each side R, level and type it prints: number of squares, V_R/R^2, mean/R^2, Var N_R/R^2,
# c = Cov(N_R, int F)/V_R, the residual variance (Var N_R - c^2 V_R)/R^2, skewness and excess kurtosis of N_R.
# Standard errors: the squares of one torus are dependent, so the tori are the independent units (block jackknife over groups of tori).
import sys, glob
import numpy as np

files = sorted(glob.glob(sys.argv[1] + '/sim_[1-9]*.npz'))
n, h, G = 1024, 0.4, 40
data = [np.load(f) for f in files]


def stats(N, I, R):
    N = N - N.mean(); I0 = I - I.mean()
    A = (R * h) ** 2
    V = np.mean(I0 ** 2); c = np.mean(N * I0) / V; v = np.mean(N ** 2)
    return np.array([V / A, v / A, c, (v - c * c * V) / A, np.mean(N ** 3) / v ** 1.5, np.mean(N ** 4) / v ** 2 - 3])


print('files:', len(files))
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
            print('  R=%6.1f squares %6d  mean/R^2 %.5f | V/R^2 %6.2f(%.2f)  Var/R^2 %.5f(%.5f)  c %+.5f(%.5f)  resid/R^2 %.5f(%.5f)  skew %+.3f(%.3f)  kurt %+.3f(%.3f)'
                  % ((R * h, N.size, N.mean() / (R * h) ** 2) + tuple(np.column_stack([est, se]).ravel())))
