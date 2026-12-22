"""Curated by Paata Ivanisvili
Hostile audit A, N116.  Tests of the Gevrey calculus of Section 4.
Norm: ||f||_{I,rho} = sum_k rho^{2k}/k!^2 sup_I |f^{(k)}|, computed from exact Taylor coefficients on a grid (k <= KMAX).
"""
import numpy as np, math, random
from math import factorial as F
random.seed(3); np.random.seed(3)

# ---- combinatorial inequality m! prod i!^{m_i} <= k! ------------------------------------------------------------
def parts(k, mx=None):
    mx = mx or k
    if k == 0: yield []; return
    for i in range(min(k, mx), 0, -1):
        for r in parts(k-i, i): yield [i]+r
worst = 0; cnt = 0
for k in range(1, 27):
    for p in parts(k):
        m = len(p); a = F(m)
        for i in p: a *= F(i)
        worst = max(worst, a/F(k)); cnt += 1
print("m! prod i!^{m_i} / k! : max over all partitions of k<=26 :", worst, "(", cnt, "partitions )")

# ---- jets: arrays J[k, point] = f^{(k)}(x)/k! ---------------------------------------------------------------------
K = 26
def mul(a, b):
    c = np.zeros_like(a)
    for k in range(K+1): c[k] = sum(a[i]*b[k-i] for i in range(k+1))
    return c
def trig(a, b, x, amp=1.0):                       # amp*sin(a x + b)
    return np.array([amp*a**k*np.sin(a*x+b+k*np.pi/2)/F(k) for k in range(K+1)])
def expo(a, x, amp=1.0): return np.array([amp*a**k*np.exp(a*x)/F(k) for k in range(K+1)])
def compose_sin(a, b, u):                         # sin(a u + b) for a jet u, by the differential equation
    s = np.zeros_like(u); c = np.zeros_like(u); s[0] = np.sin(a*u[0]+b); c[0] = np.cos(a*u[0]+b)
    for k in range(1, K+1):
        s[k] = sum(j*a*u[j]*c[k-j] for j in range(1, k+1))/k; c[k] = -sum(j*a*u[j]*s[k-j] for j in range(1, k+1))/k
    return s
def nrm(J, r): return sum(r**(2*k)/F(k)*np.abs(J[k]).max() for k in range(K+1))   # sup|f^{(k)}|/k!^2 = sup|J_k|/k!
def der(J): 
    D = np.zeros_like(J)
    for k in range(K): D[k] = (k+1)*J[k+1]
    return D[:]
x = np.linspace(0, 3, 601)
r1 = r2 = r3 = r3p = r4 = 0
for t in range(300):
    a, b, a2, b2 = random.uniform(.3, 25), random.uniform(0, 6), random.uniform(.3, 25), random.uniform(0, 6)
    rho = random.uniform(.05, .9)
    f, g = trig(a, b, x), trig(a2, b2, x)+expo(random.uniform(-2, 2), x, .3)
    r1 = max(r1, nrm(mul(f, g), rho)/(nrm(f, rho)*nrm(g, rho)))
    rp = rho*random.uniform(.3, .98)
    r2 = max(r2, nrm(der(f), rp)*(rho-rp)**2/nrm(f, rho))
    # (G3): u = x+s+xi, ||xi||_{rho'} = rho^2-rho'^2 (equality case)
    xi = trig(random.uniform(.5, 12), random.uniform(0, 6), x)+trig(random.uniform(.5, 12), random.uniform(0, 6), x, .5)
    xi *= (rho**2-rp**2)/nrm(xi, rp); u = xi.copy(); u[0] += x+0.7; u[1] += 1
    # f = sin(a v+b): sup over the image interval J is at most 1*a^k ; use the exact sup on J by a grid
    v = np.linspace(u[0].min(), u[0].max(), 601); fJ = trig(a, b, v)
    r3 = max(r3, nrm(compose_sin(a, b, u), rp)/nrm(fJ, rho))
    lo, hi = min(u[0].min(), (x+0.7).min()), max(u[0].max(), (x+0.7).max()); w = np.linspace(lo, hi, 601)
    r3p = max(r3p, nrm(compose_sin(a, b, u)-trig(a, b, x+0.7), rp)/(nrm(xi, rp)*nrm(der(trig(a, b, w)), rho)))
print("(G1) max ||fg||/(||f|| ||g||)                     ", r1)
print("(G2) max ||f'||_{r'} (r-r')^2/||f||_r             ", r2)
print("(G3) max ||f o u||_{r'}/||f||_r (extremal xi)     ", r3)
print("(G3') max ratio                                   ", r3p)
# (G4): inverse of u = x + xi: Newton on jets by series reversion on a grid
def inverse_jet(a, b, amp, y):                    # inverse of x+amp*sin(a x+b) at y: jets by the ODE v' = 1/u'(v)
    v = y.copy()
    for _ in range(60): v = v-(v+amp*np.sin(a*v+b)-y)/(1+amp*a*np.cos(a*v+b))
    J = np.zeros((K+1, len(y))); J[0] = v; J[1] = 1/(1+amp*a*np.cos(a*v+b))
    for n in range(2, K+1):                       # solve u(v(y)) = y order by order
        s = compose_sin(a, b, J)                  # J[n] still 0
        J[n] = -amp*s[n]/(1+amp*a*np.cos(a*v+b))
    return J
for t in range(120):
    rho = random.uniform(.15, .8); rp = rho*random.uniform(.5, .97); a, b = random.uniform(.5, 12), random.uniform(0, 6)
    base = nrm(trig(a, b, x), rho); amp = (rho**2-rp**2)/base
    if amp*a > .5: continue
    eps = amp*base; y = np.linspace(eps, 3-eps, 601)
    V = inverse_jet(a, b, amp, y); V[0] -= y; V[1] -= 1
    r4 = max(r4, nrm(V, rp)/eps)
print("(G4) max ||inverse displacement||_{r'}/||xi||_r   ", r4)
# (G7): |d^k e^{-1/t}| <= 9^k k!^2
import mpmath as mp
mp.mp.dps = 40
best = 0
P = [mp.mpf(1)]                                   # e^{-1/t} derivative = P_k(1/t) e^{-1/t}, P_{k+1}(s) = s^2 (P_k - P_k')
for k in range(0, 25):
    val = max(abs(mp.polyval(P[::-1], s)*mp.exp(-s)) for s in [mp.mpf(j)/8 for j in range(1, 900)])
    best = max(best, val/(mp.mpf(9)**k*mp.factorial(k)**2))
    dP = [i*P[i] for i in range(1, len(P))]+[mp.mpf(0)]
    P = [mp.mpf(0), mp.mpf(0)]+[P[i]-dP[i] for i in range(len(P))]
print("(G7) max_k<25 sup|d^k e^{-1/t}|/(9^k k!^2)        ", mp.nstr(best, 5))
