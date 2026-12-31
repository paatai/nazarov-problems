# Curated by Paata Ivanisvili
# Own check of (5.7) and (6.5): direct evaluation of the formulas of the text on a grid (no use of cert_FI.py), with D as in Proposition 6.4; and (5.7) with the exact H_*. Evidence only.
import numpy as np
from scipy.optimize import minimize_scalar
def Dof(t): return .36 if t <= .5 else .2 if t <= 1 else .12 if t <= 3 else .1 if t <= 30 else .03
a = lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
def Hstar(q, k):
    r = np.sqrt((q+k)/(1+k)); y = np.exp(np.linspace(-6, 9, 3001)); f = (.5-(1-q)*y/(1+y*y))/(2/np.pi*np.arctan(r*y)); i = f.argmin()
    g = minimize_scalar(lambda s: (.5-(1-q)*np.exp(s)/(1+np.exp(2*s)))/(2/np.pi*np.arctan(r*np.exp(s))), bounds=(np.log(y[max(i-1, 0)]), np.log(y[min(i+1, 3000)])), method='bounded'); return min(g.fun, f.min(), .5)
def n12(q, k):
    t = q/k; R = q+k/2; s = np.linspace(1/(2*t+1), 1, 4001); U = np.sqrt(np.maximum((1-q+k/2+s*R)*(R-s*R), 0)); L = 2*np.arcsinh(np.sqrt(2*t+1)); return q/(2*a(k)), (U-np.sqrt(q*(1-q+k))/L*np.arccosh(1/s)).max()
rng = np.random.default_rng(8); mH = 9; m65 = 9; m57 = 9; worst = None; ctl = 9
for i in range(60000):
    t = 10**rng.uniform(-3, 3); q = .5*10**(-rng.exponential(.5)) if i % 2 else rng.uniform(1e-3, .5); k = q/t
    if k >= .5: continue
    H = Hstar(q, k); r = np.sqrt((q+k)/(1+k)); b = 1-q if q <= .1 else 1-q/2; Hl = np.pi/4*b*q/np.arctan(r); mH = min(mH, H/Hl-1)
    n1, n2 = n12(q, k); n = n1 if t <= 1 else min(n1, n2); D = Dof(t); A = a(D); l = 1+2*D; Z2 = max(Hl, r*r); m = min(k, (1+k)*max(Hl-q, 0)/(1-q))
    v = min((Hl-l*n)/Hl, (2*A*Z2-k)/(2*A*Z2), (4*A*(Z2-l*n)-k)/(4*A*Z2), (2*A*Hl-m)/(2*A*Hl), (4*A*(Hl-l*n)-m)/(4*A*Hl))
    if v < m65: m65 = v; worst = (round(q, 4), round(k, 5), round(t, 3))
    d = np.linspace(0, k/(1+k), 60); Z = np.maximum(H, q+(1-q)*d); m57 = min(m57, ((Z-l*n)/Z).min(), ((A*np.minimum(2*Z, 4*(Z-l*n))-(1+k)*d)/(4*A*Z)).min()); ctl = min(ctl, (Hl-1.12*l*n)/Hl)
print('H_*/H_low - 1 >= %.4f | (6.5): smallest relative margin %.4f at (q,k,tau) = %s | (5.7) with the exact H_*: %.4f | control (n enlarged by 12 percent): %.3f' % (mH, m65, worst, m57, ctl))
# Section 6.3: the constants for q >= 1000 k, on a grid, with the formulas of the text
w = [9]*5
for t in 10**np.linspace(3, 9, 400):
    L = 2*np.arcsinh(np.sqrt(2*t+1)); c = min(.09, 1.3/L); D = c/10
    for q in np.linspace(1e-4, .5, 200):
        k = q/t; Us = np.sqrt(q*(1-q+k)); R = q+k/2; e0 = k/(2*a(D)); U = lambda x: np.sqrt((1-q+k/2+x)*(R-x)); mU = max(U(-k/2), U(k/2), (1+k)/2 if -k/2 <= q-.5 else 0)
        w[0] = min(w[0], (U(R/4)-U(R/2))/Us-.1); w[1] = min(w[1], .24-(2*D*mU+e0)/(c*Us)); w[2] = min(w[2], (.1*c*q-k/2)/(c*q)); w[3] = min(w[3], .76*c-k); y = .998; w[4] = min(w[4], 2/np.pi*np.arctan(y*np.sqrt((q+k)/(1+k)))-.55*np.sqrt(q))
print('Section 6.3, margins (all must be >= 0): Step 2 %.4f, Step 3 %.4f, Step 4 %.4f and %.5f, Step 5 %.4f' % (w[0], w[1], w[2], w[4], w[3]))
