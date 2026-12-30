# Curated by Paata Ivanisvili
# Hostile audit of n129_C4: re-check of (6.8) of [C3], on which the constant 9 in Section 2 rests.
# T(s,e) = int_0^1 log( sqrt(4 mu^2/tau^2+s^2)+B ) dtau, B = (2.7+mu)/5+3.98e+1.15s, mu = 1+3s/(4 pi)-e.
import numpy as np
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(300); u = (xg+1)/2; tau = u**3; wt = wg/2*3*u**2
def T(s, e, c=2.7):
    mu = 1+3*s/(4*np.pi)-e; B = (c+mu)/5+3.98*e+1.15*s
    return np.sum(wt*np.log(np.sqrt(4*mu*mu/tau**2+s*s)+B))
def scan(c, smax=12, ds=.02, de=.02):
    best = (-9,)
    for s in np.arange(0, smax+1e-9, ds):
        for e in np.arange(0, 1+3*s/(4*np.pi)+1e-9, de):
            v = T(s, min(e, 1+3*s/(4*np.pi)), c)-.5*np.log(1+s*s/4)
            if v > best[0]: best = (v, s, e)
    return best
b = scan(2.7); print('max of T-(1/2)log(1+s^2/4), grid .02: %.5f at s=%.2f, e=%.2f; log 9-0.005 = %.5f' % (*b, np.log(9)-.005))
b = scan(2.71); print('the same with 2.71 (Lemma 2.2): %.5f at s=%.2f, e=%.2f' % b)
# large s, all e: log(s/2) in place of (1/2)log(1+s^2/4)
print('s=1000:', max(T(1000, e)-np.log(500) for e in np.linspace(0, 1+3000/(4*np.pi), 3001)))
Y, R = 5, .75
print('Step 6 numbers: %.5f (printed 3.98)' % (np.sqrt(.25+Y*Y)/((R-.5)*np.sqrt(R*R+Y*Y))))
r = np.exp(np.linspace(np.log(.25), np.log(1e7), 2000001)); g = 1/(r*np.sqrt((r+.5)**2+Y*Y))
f = g*r; x = np.log(r)
print('                %.5f (printed 1.15)' % (np.sqrt(.25+Y*Y)/np.pi*np.sum((f[1:]+f[:-1])/2*np.diff(x))))
