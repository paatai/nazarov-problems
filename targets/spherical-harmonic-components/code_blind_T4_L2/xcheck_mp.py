"""Cross-check of the float64 recurrence: (a) against mpmath.legenp for moderate n,
(b) against the same recurrence run in 80-digit arithmetic for n = 1008."""
from mpmath import mp, mpf, legenp, cos, sin, sqrt, factorial, log, fabs, gamma, pi
from legendre import pnm
import numpy as np
mp.dps = 80
for (n, m, th) in [(56, 28, 0.3), (56, 28, 0.9), (56, 2, 0.05), (112, 56, 0.2)]:
    N = sqrt((2*n+1)/mpf(2) * factorial(n-m)/factorial(n+m))
    v = N * legenp(n, m, cos(mpf(th)))
    sg, lp, _ = pnm(n, m, np.array([th]))
    print("(a)", n, m, th, "mp log|p| =", mp.nstr(log(fabs(v)), 14), " float =", repr(lp[0]))

def rec_mp(n, m, th):
    th = mpf(th); c, s = cos(th), sin(th)
    cm = sqrt((2*m+1)/mpf(2) * gamma(m+mpf(1)/2)/(sqrt(pi)*gamma(m+1)))
    a, b = mpf(0), cm * s**m
    a, b = b, sqrt(2*m+3)*c*b
    for k in range(m+2, n+1):
        ak = sqrt(mpf(4*k*k-1)/(k*k-m*m)); bk = sqrt(mpf((2*k+1)*((k-1)**2-m*m))/((2*k-3)*(k*k-m*m)))
        a, b = b, ak*c*b - bk*a
    return b
for (n, m, th) in [(1008, 504, 0.05), (1008, 504, 0.54), (1008, 36, 0.05)]:
    v = rec_mp(n, m, th)
    sg, lp, _ = pnm(n, m, np.array([th]))
    print("(b)", n, m, th, "mp log|p| =", mp.nstr(log(fabs(v)), 14), " float =", repr(lp[0]))
