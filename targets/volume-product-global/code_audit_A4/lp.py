# Curated by Paata Ivanisvili
"""Proposition 8 of constructor_A4.md without its proof and without the parameter t.  Unknowns x_k = |r_k|^2 >= 0 (k = 4,6,...,Kmax) and P >= 0.
Lemma 7: (a) (n-1)P = -sum E_k lam_k x_k; (b) sum E_k x_k <= (n-1)^2 e^om ell P; (c) e^{-om-tau} sum x_k <= -m(n-1) sum lam_k x_k+(1-m)e^tau (n-1)P.
Normalize sum x_k = 1.  V(R,m) = maximum of (right side of (c) - left side) under (a), (b).  If V(R,m) < 0 for all m in [R^{-(n-1)},1], only r = 1 is possible.
Printed: max over m of V at R = R_n of Theorem 6 (must be < 0) and the largest R for which it is negative (found by bisection).
n = 2 (Radon curves) is a control: V must be >= 0 for every R > 1.   usage: OPENBLAS_NUM_THREADS=1 python3 lp.py"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import linprog
def data(n, K):
    k = np.arange(4, K+1, 2); lam = []; l = -1./(n-1) if n > 1 else 0
    for kk in k: l = -l*(kk-1)/(n+kk-3); lam.append(l)
    return k, k*(k+n-2.), np.array(lam)
def V(n, R, m, K=600):
    k, E, lam = data(n, K); tau = np.log(R); om = (n-1)*tau; ell = 1+np.sqrt(R)*(n*R*R-1)
    s = E.max()                                                     # scaling: unknown y_k = E_k x_k / n keeps the matrix well conditioned
    c = np.append((-m*(n-1)*lam-np.exp(-om-tau))/E*n, (1-m)*np.exp(tau)*(n-1))
    Aeq = np.vstack([np.append(lam*n, n-1), np.append(n/E, 0)]); beq = [0, 1]
    Aub = np.append(np.full(len(k), float(n)), -(n-1)**2*np.exp(om)*ell)[None, :]
    r = linprog(-c, A_ub=Aub, b_ub=[0], A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*(len(k)+1), method="highs")
    return -r.fun if r.status == 0 else -np.inf if r.status == 2 else np.nan
def worst(n, R, K=600): return max(V(n, R, m, K) for m in np.linspace(R**-(n-1), 1, 5))
print("n=2 control: ", " ".join("R=%.4f: %.2e" % (R, worst(2, R)) for R in (1.0001, 1.001, 1.01, 1.05)))
Rn = {3: 1.0036, 4: 1.0185, 5: 1.0335, 6: 1.044}
for n in (3, 4, 5, 6, 7, 8, 10, 15, 20, 50, 100):
    R = Rn.get(n, (1+n*n/140)**(1/(n-1))); w = worst(n, R); w2 = worst(n, R, 1500) if n <= 6 else w
    lo, hi = R, 1+3*(R-1)+.02
    for _ in range(30):
        mid = (lo+hi)/2
        if worst(n, mid) < 0: lo = mid
        else: hi = mid
    print("n=%3d: R_n=%.4f, max_m V = %.4f (degrees up to 1500 for n<=6: %.4f); largest admissible R: %.4f, i.e. R^(n-1)-1 = %.4f (text %.4f)" % (n, R, w, w2, lo, lo**(n-1)-1, R**(n-1)-1))
