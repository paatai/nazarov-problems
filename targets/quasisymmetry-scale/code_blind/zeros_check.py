"""Evidence for Q2 (bound on the first zero) and for the background positivity used in Q1.

theta_{n,1} = arccos(largest zero of P_n).  Proved in the reconstruction (Sturm comparison):
    theta_{n,1} < j01/(n+1/2) < j01/sqrt(n(n+1)).
Also: min_{theta<=c/n} P_n(cos theta) = P_n(cos(c/n)) -> J_0(c) (Mehler-Heine).
"""
import numpy as np
from scipy.special import roots_legendre, eval_legendre, j0, jn_zeros

j01 = jn_zeros(0, 1)[0]
worst_gap = np.inf
viol = 0
rows = []
for n in list(range(1, 201)) + [300, 500, 1000, 2000, 3000]:
    x, _ = roots_legendre(n)
    th1 = np.arccos(x.max())
    b1 = j01 / (n + 0.5)
    b2 = j01 / np.sqrt(n * (n + 1))
    if not (th1 < b1 < b2):
        viol += 1
    worst_gap = min(worst_gap, (b1 - th1) / b1)
    if n in (1, 2, 3, 5, 10, 50, 200, 1000, 3000):
        rows.append((n, th1, b1, b2, n * th1))
print("violations of theta_{n,1} < j01/(n+1/2) < j01/sqrt(lambda_n):", viol)
print("min relative margin (b1-theta)/b1 over tested n: %.3e" % worst_gap)
print(" n   theta_{n,1}     j01/(n+1/2)    j01/sqrt(lam)   n*theta_{n,1}")
for r in rows:
    print("%5d  %.10f  %.10f  %.10f  %.6f" % r)

print("\nbackground: min over [0,c/n] of P_n(cos theta) (grid) vs J_0(c)")
for c in (1.0, 2.0, 2.3, 2.4):
    out = []
    for n in (10, 100, 1000, 10000):
        th = np.linspace(0, c / n, 2001)
        out.append(eval_legendre(n, np.cos(th)).min())
    print("c=%.1f  J0(c)=%.5f  n=10,100,1000,10000 ->" % (c, j0(c)), " ".join("%.5f" % v for v in out))
