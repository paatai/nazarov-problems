# Curated by Paata Ivanisvili
# More scales for the perpendicular-segment set of covariance.py (N = 4): max of |h_Q| by generation of Q.  usage: python3 covariance_deep.py 4 5 6
import sys, numpy as np
src = open("covariance.py").read(); src = src[:src.index("rng = ")].replace("hermgauss(6)", "hermgauss(4)"); exec(src)
def huov(k, N=4):
    y = np.zeros(1, complex)
    for _ in range(k): y = np.concatenate([((j + .5) / N - .5) + 1j * y / N for j in range(N)])
    return y
for k in [int(a) for a in sys.argv[1:]]:
    y = huov(k); n = len(y); m = np.full(n, 1. / n); U, C = fields(y, m, 1. / n)
    UC = (U * C) @ WV; U1 = U @ WV; C1 = C @ WV; U2 = (abs(U)**2) @ WV; C2 = (abs(C)**2) @ WV; out = []
    for j in range(k, -1, -1):
        b = lambda f: f.reshape(-1, 4**j).mean(axis=1)
        out.append(abs(-3 / np.pi**2 * (b(UC) - b(U1) * b(C1))).max())
    print("levels %d: Var(C_r) = %.3f, Var(u_r) = %.3f, max|h_Q| by generation 0..%d: %s" % (k, C2.mean() - abs(C1.mean())**2, U2.mean() - abs(U1.mean())**2, k, " ".join("%.3f" % v for v in out)), flush=True)
