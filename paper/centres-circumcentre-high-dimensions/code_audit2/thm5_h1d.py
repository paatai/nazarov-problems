# Curated by Paata Ivanisvili
# Theorem 5(c), m = 1: independent numerical test of 2 h_{1,d} = c_d.
# (1) c_d from (1.1); number of sign changes of (1.1) on (0, d/(d+1)).
# (2) J(F) <= 0 for random concave F on [-1,1] with 0 <= F <= sqrt(1-x^2); equality for F_0.
# (3) ascent over piecewise linear concave F (hull of points (x_i, h_i), h_i <= sqrt(1-x_i^2)).
import numpy as np
from mpmath import mp, mpf, quad, sqrt, findroot
mp.dps = 30
def eq(d, g):
    eta = (d+1)*g/mpf(d)
    return quad(lambda t: (t-g)*t**(d-2)*sqrt(1-t*t), [eta, (eta+1)/2, 1]) - eta**d/((d-1)*d*(d+1))
def cd(d):
    lo, hi = mpf('0.001'), mpf(d)/(d+1)-mpf(10)**-12
    for _ in range(90):
        mid = (lo+hi)/2
        if eq(d, mid) > 0: lo = mid
        else: hi = mid
    return (lo+hi)/2
c = {d: cd(d) for d in range(2, 16)}
for d in (2,3,4,5,6,8,10,14):
    gs = [mpf(i)/200*mpf(d)/(d+1) for i in range(1,200)]
    s = [eq(d,g) > 0 for g in gs]
    print(d, 'c_d =', mp.nstr(c[d], 12), ' sign changes of (1.1):', sum(s[i]!=s[i+1] for i in range(len(s)-1)))
x = np.linspace(-1, 1, 4001)
def hull(px, ph):
    pts = sorted(zip(px, ph)); st = []
    for p in pts:
        while len(st) >= 2 and (st[-1][1]-st[-2][1])*(p[0]-st[-2][0]) <= (p[1]-st[-2][1])*(st[-1][0]-st[-2][0]): st.pop()
        st.append(p)
    a = np.array(st); return np.interp(x, a[:,0], a[:,1])
def quo(F, d):
    return (d-1)/d*np.trapezoid(F**d, x)/np.trapezoid(F**(d-1), x)
rng = np.random.default_rng(1)
for d in (2,3,4,6,10):
    best = 0
    for _ in range(4000):
        k = rng.integers(1, 9); px = rng.uniform(-1, 1, k)
        ph = np.sqrt(1-px**2)*rng.uniform(0, 1, k)**rng.choice([0.1, 0.5, 1])
        F = hull(np.r_[-1, 1, px], np.r_[0, 0, ph]); best = max(best, quo(F, d))
    # ascent
    gx = np.cos(np.linspace(0, np.pi, 81)); up = np.sqrt(np.maximum(1-gx**2, 0)); lam = rng.uniform(0.3, 1, 81)
    val = quo(hull(gx, up*lam), d); step = 0.3
    for it in range(12000):
        l2 = lam.copy(); i = rng.integers(0, 81, 3); l2[i] = np.clip(l2[i]+step*rng.normal(size=3), 0, 1)
        v2 = quo(hull(gx, up*l2), d)
        if v2 >= val: lam, val = l2, v2
        if it % 3000 == 2999: step *= 0.5
    eta = float((d+1)*c[d]/d); u = np.sqrt(1-eta**2)
    F0 = np.where(np.abs(x) <= u, np.sqrt(np.maximum(1-x**2, 0)), eta*(1-np.abs(x))/(1-u))
    print('d', d, 'random max', round(best, 6), 'ascent', round(val, 6), 'F_0', round(quo(F0, d), 6), 'c_d', round(float(c[d]), 6))
