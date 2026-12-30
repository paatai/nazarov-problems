# Curated by Paata Ivanisvili
"""Dual linear programme for the three-point method in all dimensions at once (d = infinity).
Test functions: symmetrisations of (b+c)^{-u1}(a+c)^{-u2}(a+b)^{-u3}, u1+u2+u3=s, 0<u_i<s/2.
Multiplier of degree k (powers of y.z) and frequency tau=2*eta (positive constants dropped):
   M_u(k,eta) = sum_j (1/Gamma(u_j)) 2 Re[ Gamma((k+s)/2-u_{j+1}+i eta) Gamma((k+s)/2-u_{j+2}-i eta) ].
Dual object: sum kappa_u M_u >= 0 for all k, eta; = 0 at (k,eta)=(1,0); not identically zero.
usage: dual_all_d.py s step kmax"""
import sys, numpy as np
from scipy.special import loggamma, gammaln
from scipy.optimize import linprog
s = float(sys.argv[1]); step = float(sys.argv[2]); kmax = int(sys.argv[3])
us = []
g = np.arange(step/2, s/2, step)
for i, u1 in enumerate(g):
    for u2 in g[i:]:
        u3 = s-u1-u2
        if u2 <= u3+1e-9 and u3 < s/2-1e-9: us.append((u1, u2, u3))
us = np.array(us); print('s', s, 'number of test functions', len(us))
ks = np.unique(np.concatenate([np.arange(0, 40), np.round(np.geomspace(40, kmax, 40)).astype(int)]))
def etas(k): return np.concatenate([[0.0], np.linspace(0.05, 6, 60), np.geomspace(6.3, 40*(1+k/10), 40)])
rows = []; lab = []
for k in ks:
    for e in etas(k):
        x = (k+s)/2; base = 2*loggamma(x-s/3+1j*e).real
        r = np.zeros(len(us))
        for j in range(3):
            a, b, c = us[:, j], us[:, (j+1) % 3], us[:, (j+2) % 3]
            r += 2*np.exp(loggamma(x-b+1j*e)+loggamma(x-c-1j*e)-gammaln(a)+gammaln(s/3)-base).real
        rows.append(r); lab.append((k, e))
A = np.array(rows); lab = np.array(lab)
col = np.abs(A[:60*3]).max(axis=0); A = A/col          # scale columns by small-k size
rn = np.abs(A).max(axis=1); A = A/rn[:, None]           # scale rows
i10 = [i for i, (k, e) in enumerate(lab) if k == 1 and e == 0][0]
# maximise the minimal scaled margin at rows with k in {0,2} , 1<=eta<=6 subject to all rows >= 0, row(1,0)=0, |kappa|<=1
n = A.shape[1]
sel = [(k in (0,)) and 0.5 <= e <= 6 for k, e in lab]
c = -A[np.array(sel)].sum(axis=0)
mask = np.arange(len(lab)) != i10
res = linprog(c, A_ub=-A[mask], b_ub=np.zeros(mask.sum()), A_eq=A[[i10]], b_eq=[0], bounds=[(-1, 1)]*n, method='highs')
print('status', res.status, 'max of the degree-0 part:', -res.fun)
if res.status == 0 and -res.fun > 1e-9:
    m = A @ res.x; print('min row', m[mask].min(), 'largest |kappa|', np.sort(np.abs(res.x))[-5:])
