# Random numerical checks of the explicit formulas used in constructor_A.md (hostile audit A).
import numpy as np
rng = np.random.default_rng(1)
d = 3
def lp(t, x): return -0.5*d*np.log(2*np.pi*t) - np.dot(x, x)/(2*t)      # log heat kernel
worst = {}
def rec(k, e): worst[k] = max(worst.get(k, 0.0), abs(e))
for it in range(2000):
    x, y, v0 = rng.normal(size=d)*5, rng.normal(size=d)*5, None
    s, T = rng.normal()*3, 16+100*rng.random(); t = s+T; tau = np.sqrt(T)
    v0 = (y-x)/T
    # Lemma 3(c): density of the bridge at the two inner points against the product of the tilted free laws
    g1, g2 = rng.normal(size=d)*np.sqrt(tau), rng.normal(size=d)*np.sqrt(tau)
    a, b = x+v0*tau+g1, y-v0*tau+g2
    lhs = lp(tau, a-x)+lp(T-2*tau, b-a)+lp(tau, y-b)-lp(T, y-x)-lp(tau, g1)-lp(tau, g2)
    rec('3c density', lhs-(0.5*d*np.log(T/(T-2*tau))-np.dot(g2-g1, g2-g1)/(2*(T-2*tau))))
    # Lemma 3(d): log ratio of heat kernels
    th, thp = 0.1+rng.random(), 0.1+rng.random(); u, k = rng.normal(size=d), rng.normal(size=d)
    rec('3d ratio', lp(thp, u+k)-lp(th, u)-(0.5*d*np.log(th/thp)+np.dot(u, u)*(thp-th)/(2*th*thp)-np.dot(u, k)/thp-np.dot(k, k)/(2*thp)))
    # Lemma 3(e): mean of the second law at time r1
    a1, a2 = rng.normal(size=d), rng.normal(size=d); y2 = rng.normal(size=d); g = rng.normal(size=d)
    X = y-a1*th+g
    rec('3e shift', np.max(np.abs((X-y2+a2*thp)-(g+(y-y2)+(a2-a1)*thp+a1*(thp-th)))))
    # Prop 7(e): p_{t-s}(x-y+v(t-s)) = p exp(-v.(x-y)-|v|^2(t-s)/2) and the powers of e in G_v
    v = rng.normal(size=d)
    rec('7e tilt', lp(T, x-y+v*T)-(lp(T, y-x)-np.dot(v, x-y)-0.5*np.dot(v, v)*T))
    rec('7e transport', (-np.dot(v, y)+0.5*np.dot(v, v)*t)+(-np.dot(v, x-y)-0.5*np.dot(v, v)*T)-(-np.dot(v, x)+0.5*np.dot(v, v)*s))
    # Theorem D, Step 1: h_T
    TT, ts, tt = 50+100*rng.random(), rng.normal(), rng.normal()
    gam = TT**2/((TT+tt)*(TT+ts))
    rec('D1 h_T', lp(TT+tt, y+v*TT)-lp(TT+ts, v*TT)-(0.5*d*np.log((TT+ts)/(TT+tt))-np.dot(y, y)/(2*(TT+tt))-TT/(TT+tt)*np.dot(v, y)+0.5*gam*(tt-ts)*np.dot(v, v)))
    # Step 3: density of G_v(x,-T) Z^{0,t*}_{x,-T}
    Tp = TT+ts
    rec('D3 density', -np.dot(v, x)-0.5*np.dot(v, v)*TT+lp(Tp, x)-(0.5*np.dot(v, v)*ts+lp(Tp, x+v*Tp)))
    # Step 5 and Section 4.6: completing the square
    bb = rng.normal(size=d)
    rec('D5 square', -np.dot(bb, x)+lp(TT, x)-(0.5*np.dot(bb, bb)*TT+lp(TT, x+bb*TT)))
    z = x-y+bb*TT
    rec('4.6 square', -np.dot(bb, x)+lp(TT, y-x)-(-np.dot(bb, y)+0.5*np.dot(bb, bb)*TT+lp(TT, z)))
    zp = z+y
    rec('4.6 shift', lp(TT, zp-y)-(lp(TT, zp)+np.dot(zp, y)/TT-np.dot(y, y)/(2*TT)))
for k, e in worst.items(): print('%-16s max error %.2e' % (k, e))
# Lemma 5: u e^u <= e^{2u}; 14^2 > 192; P(N>2) < 1/16
from math import erfc, sqrt
us = np.linspace(-50, 50, 200001); print('u e^u <= e^{2u}:', bool(np.all(us <= np.exp(us)+1e-12)), ' P(N>2) =', 0.5*erfc(2/sqrt(2)), '< 1/16')
# exponents
for sig in (0.1, 0.5, 0.9, 0.99):
    de = (1-sig)/4; ep = de/40
    print('sigma', sig, ' (1-de)(2-sig)-1 =', round((1-de)*(2-sig)-1, 6), ' 1-2de-sig =', round(1-2*de-sig, 6), ' 3ep-de/4 =', round(3*ep-de/4, 6), ' p0(sigma) =', round(8*(3*d+2)*3/(0.25*ep)))
print('Prop 8: 3/200-1/8+3/200 =', 3/200-1/8+3/200, ' p0 =', 8*(2*d+2)*2/(0.25*0.01))
