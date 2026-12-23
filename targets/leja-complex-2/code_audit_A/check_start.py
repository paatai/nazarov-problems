# Curated by Paata Ivanisvili
# Hostile audit of constructor_A.md (target leja-complex-2): Theorem A for tau = 1 and starting points a in the open disc close to the circle.
# The exponent should not depend on a.  Points x_1, x_2, ... are maxima on a grid of T refined by Newton steps.  Evidence only.
# usage: python3 check_start.py [all]      (one process; the third column is a maximum over about 60-100 sampled k, with "all" over all k)
import sys
import numpy as np
ALL = len(sys.argv) > 1 and sys.argv[1] == 'all'
G = 2**15; th = 2*np.pi*np.arange(G)/G; Z = np.exp(1j*th)
def leja(a, n):
    X = [complex(a)]; L = np.log(np.abs(Z-X[0])+1e-300)
    for m in range(1, n):
        i = int(np.argmax(L)); t = th[i]; x = np.array(X)
        for _ in range(6):
            z = np.exp(1j*t); q = 1j*z/(z-x); d1 = q.real.sum(); d2 = ((-z/(z-x))-(1j*z/(z-x))**2).real.sum()
            if d2 >= 0 or abs(d1/d2) > 2*np.pi/G: break
            t -= d1/d2
        X.append(np.exp(1j*t)); L += np.log(np.abs(Z-X[-1])+1e-300)
    return np.array(X), L
print("a, n: log|w_n'(x_0)|/log n, min over k of log(|w_n'(x_k)|/||w_n||)/log n, log(max_k ||w_n/(z-x_k)||/|w_n'(x_k)|)/log n, log||w_n||/log n")
for a in (0.0, 0.5, 0.9, 0.99, 0.999, 0.9999):
    for n in (100, 101, 400, 777, 1023):
        X, L = leja(a, n); D = np.abs(X[:, None]-X[None, :])+np.eye(n); wp = np.log(D).sum(1); T = L.max()
        ell = max((L-np.log(np.abs(Z-X[k])+1e-300)).max()-wp[k] for k in range(0, n, 1 if ALL else max(1, n//60)))
        print("%.4f %5d: %6.2f %6.2f %6.2f %6.2f" % (a, n, wp[0]/np.log(n), (wp-T).min()/np.log(n), ell/np.log(n), T/np.log(n)), flush=True)
