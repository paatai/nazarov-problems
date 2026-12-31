# Curated by Paata Ivanisvili
# Floating-point test (evidence only) of Section 6, written from the formulas in the paper, independent of cert_FI.py.
import numpy as np
rng = np.random.default_rng(7)
a = lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
def Hs(q, k):                                                   # H_* of (5.6), by minimization on a grid in y
    rho = np.sqrt((q+k)/(1+k)); y = np.concatenate([np.exp(np.linspace(-6, 12, 60001))])
    return ((.5-(1-q)*y/(1+y*y))/(2/np.pi*np.arctan(rho*y))).min()
def Hlow(q, k):
    b = 1-q if q <= .1 else 1-q/2; return np.pi/4*b*q/np.arctan(np.sqrt((q+k)/(1+k)))
S = np.linspace(0, 1, 4001)[1:]
def n2(q, k):
    t = q/k; R = q+k/2; s = S[S >= 1/(2*t+1)]; s = np.concatenate([[1/(2*t+1)], s]); La = 2*np.arcsinh(np.sqrt(2*t+1))
    return (np.sqrt(np.maximum((1-q+k/2+s*R)*(R-s*R), 0))-np.sqrt(q*(1-q+k))*np.arccosh(1/s)/La).max()
def DD(t): return .36 if t <= .5 else .2 if t <= 1 else .12 if t <= 3 else .1 if t <= 30 else .03
m = {i: 9. for i in range(5)}; mh = 9.
for _ in range(20000):
    t = 10**rng.uniform(-3, 3); q = 10**rng.uniform(-6, np.log10(.5)); k = q/t
    if k >= .5: continue
    H = Hlow(q, k); mh = min(mh, Hs(q, k)/H-1) if _ % 20 == 0 else mh
    n = q/(2*a(k)) if t <= 1 else min(q/(2*a(k)), n2(q, k)); D = DD(t); l = 1+2*D; aa = a(D); r2 = (q+k)/(1+k); Z2 = max(H, r2); mm = min(k, (1+k)*max(H-q, 0)/(1-q))
    v = [(H-l*n)/H, 2*aa*Z2/k-1, 4*aa*(Z2-l*n)/k-1, (2*aa*H-mm)/H, (4*aa*(H-l*n)-mm)/H]
    for i in range(5): m[i] = min(m[i], v[i])
print('H_*/H_low - 1, minimum:', mh); print('(6.4): smallest relative margins of the five inequalities:', [round(float(m[i]), 4) for i in range(5)])
# Section 6.3: b <= 1/2 and l <= 1/2 directly, with the true u_Sigma
import sys; sys.path.insert(0, '.')
from check_geometry import Mart
w1 = w2 = 9.
for _ in range(120):
    t = 10**rng.uniform(3, 6); q = 10**rng.uniform(-3, np.log10(.5)); k = q/t; R = q+k/2; La = 2*np.arcsinh(np.sqrt(2*t+1)); c = min(.09, 1.3/La); D = c/10; e0 = k/(2*a(D))
    n1 = q/(2*a(k)); ss = np.linspace(0, 1, 4001)**2*(R+k/2); x = -k/2+ss                # x in gap and Sigma_2; bound of Lemma 6.2 in place of u_Sigma
    U = np.sqrt(np.maximum((1-q+k/2+x)*(R-x), 0)); ub = np.where(x < k/2, 0, U-np.sqrt(q*(1-q+k))*np.arccosh(np.maximum(R/np.maximum(x, k/2), 1))/La)
    uh = np.maximum.accumulate(ub[::-1])[::-1]; l = (1+2*D)*uh+e0; w2 = min(w2, .5-l[0])
    L = 1-q
    for de in np.concatenate([np.linspace(.01, .99, 25)*L, L/2+np.linspace(-.05, .05, 11)*np.sqrt(q)]):
        f = 1/np.pi*np.sqrt(de*(L-de))/((ss+de)*np.sqrt(ss+L)); r = np.sqrt(ss); I = np.trapezoid((U-l)*f*2, r)
        xi = -k/2-de; b = np.sqrt((1-q+k/2+xi)*(R-xi))-I; w1 = min(w1, (.5-b)/q)
print('Section 6.3: min of (1/2-b)/q =', w1, '; min of 1/2 - l =', w2)
