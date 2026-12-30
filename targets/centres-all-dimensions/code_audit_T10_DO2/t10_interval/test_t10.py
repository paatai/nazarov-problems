# Curated by Paata Ivanisvili
# N121 audit of Theorem 10: the bounds of own_t10.cpp against direct quadrature of the definitions in Section 11.3 / 9.2, and on boxes
import ctypes, numpy as np, math
from scipy.special import erf
from numpy.polynomial.legendre import leggauss
L = ctypes.CDLL('./libown.so'); Cn = ctypes.CDLL('./libcons.so'); rng = np.random.default_rng(7)
def own(box, s):
    v = (ctypes.c_double*10)(*box); o = (ctypes.c_double*17)(); L.bounds(v, ctypes.c_double(s), o); return np.array(o[:])
gx, gw = leggauss(24)
def grid(a, b, m):
    e = np.linspace(a, b, m+1); h = (e[1:]-e[:-1])/2; c = (e[1:]+e[:-1])/2
    return (c[:, None]+h[:, None]*gx).ravel(), (h[:, None]*gw).ravel()
P, WP = grid(0, math.pi/2, 40); Q, WQ = grid(0, math.pi/2, 5); WQ = WQ*2/math.pi
phi = lambda x: np.exp(-x*x/2)/math.sqrt(2*math.pi); Phi = lambda x: .5*(1+erf(x/math.sqrt(2)))
E6 = 15*math.sqrt(2*math.pi)/16; E5 = 8*math.sqrt(2)/(3*math.sqrt(math.pi)); KS = [0, .25, .5, .75, 1.]
X, WX = grid(0, 9, 40)
def exact(c, t, y, h, mu, s, bv):
    th = t*y; m2 = h*h*t*t*(1-y*y); C, S = np.cos(P), np.sin(P); out = []
    pos = lambda z: np.sqrt(np.maximum(z, 0))
    for k in KS:
        R2 = 1-th+k*th*(y-t)-k*k*m2; V = th-k*th*(y-t)-k*k*th*th
        out.append(.5*np.sum(WP*np.maximum(t*C, k*th*C+pos(R2*S*S-V*C*C))))
    H = []
    for k in KS:
        R2 = 1-th+k*th*(y-t)-k*k*m2; V = th-k*th*(y-t)-k*k*th*th; Lk = max(min(R2, (1+k*t)*s*(1-th)), R2/2)
        a = Lk*np.cos(Q)**2+(R2-Lk)*np.sin(Q)**2
        H.append(np.sum(WP*S*(np.maximum(t*C[:, None], k*th*C[:, None]+pos(a[None, :]*(S*S)[:, None]-V*(C*C)[:, None])) @ WQ)))
    A = .5*np.sum(WP*np.maximum(c*C, pos(S*S-th)))
    w2 = s*np.cos(Q)**2+(1-s)*np.sin(Q)**2
    Hc = np.sum(WP*S*(np.maximum(c*C[:, None], pos((1-th)*w2[None, :]*(S*S)[:, None]-th*(C*C)[:, None])) @ WQ))
    # A_T: a(tau) by quadrature in g, then the best tau_0 on a fine grid
    G = X; Wg = 2*WX*phi(G); tau = np.linspace(0, 8, 401); dt = tau[1]
    mid = (tau[1:]+tau[:-1])/2; at = np.array([np.sum(Wg*np.maximum(pos((1-th)*G*G-th*x*x), c*x)) for x in mid])
    f1 = np.concatenate([[0], np.cumsum(at*phi(mid)*dt)]); g2 = phi(mid)*np.maximum(c*mid, bv*mid+6/7*mu*E6)*dt; f2 = np.concatenate([np.cumsum(g2[::-1])[::-1], [0]])
    AT = math.sqrt(math.pi/2)*np.max(f1+f2)
    D = .5*np.sum(WP*np.maximum(np.maximum(c*C, pos(m2/th*S*S-th*C*C) if th > 0 else 0*C), .5*((c+y)*C+((math.sqrt(m2)/t if t > 0 else 0)-math.sqrt(1-t*t)/6)*S)))
    k2 = 5/7*mu*E5; m = np.maximum(c*C, pos(s*(1-th)*S*S-th*C*C)); a = bv*C; dd = np.maximum(m-a, 1e-300)
    Lam = np.where(m > a, m+math.sqrt(2/math.pi)*k2-dd*erf(k2/(math.sqrt(2)*dd)), a+math.sqrt(2/math.pi)*k2)
    return np.array(out+H+[A, Hc, AT, D, .5*np.sum(WP*Lam)])
def Uex(c, t, mu):
    z = (6*c-t)/5; b0 = 5*z/7; l = math.sqrt(1+b0*b0+2*b0*t); K0 = 8/7*l-(1+b0*t)/l; Cs = math.sqrt(1+K0*K0)+1/28
    q1 = 1-mu*mu-.25*(1-mu+5/7*z*t); q2 = 1-5/7*mu*mu-.25*(1+5/7*z*t-Cs*mu)-l*l/49; return min(z+mu/5, z/(1-1/16), 7/5*math.sqrt(max(0, min(q1, q2))))
names = ['J0', 'J.25', 'J.5', 'J.75', 'J1', 'Hk0', 'Hk.25', 'Hk.5', 'Hk.75', 'Hk1', 'A', 'H(c)', 'A_T', 'D', 'C1']
mn = np.full(15, 9.); mx = np.full(15, -9.); du = 0
for it in range(300):
    t = rng.random()*.99*(rng.random() if it % 2 else 1); c = 1-(1+5/16-t)/6*rng.random(); y, h = rng.random(2); mu = .38*rng.random(); s = .5+.5*rng.random()
    o = own([c, c, t, t, y, y, h, h, mu, mu], s); du = max(du, abs(o[0]-Uex(c, t, mu))); e = exact(c, t, y, h, mu, s, o[1]); dlt = e-o[2:]; mn = np.minimum(mn, dlt); mx = np.maximum(mx, dlt)
print('points: |U-U_exact| <= %.1e; exact minus lower bound (min, max):' % du)
for a, x, z in zip(names, mn, mx): print('   %-6s %.2e  %.2e' % (a, x, z))
mb = np.full(15, 9.); ub = 9
for it in range(250):
    w = 10**(-1-1.5*rng.random()); lo = []; t = rng.random()*.98*(rng.random() if it % 2 else 1); tb = min(.99, t+w*rng.random()); ca = 1-(1+5/16-t)/6*rng.random(); cb = min(1, ca+w*rng.random()); ya = rng.random(); yb = min(1, ya+3*w*rng.random()); ha = rng.random(); hb = min(1, ha+3*w*rng.random()); ma = .36*rng.random(); m_b = ma+w*rng.random(); s = .5+.5*rng.random()
    o = own([ca, cb, t, tb, ya, yb, ha, hb, ma, m_b], s)
    for j in range(4):
        r = rng.random(5); r = np.where(rng.random(5) < .5, np.round(r), r); p = [ca+(cb-ca)*r[0], t+(tb-t)*r[1], ya+(yb-ya)*r[2], ha+(hb-ha)*r[3], ma+(m_b-ma)*r[4]]
        bvp = math.sqrt((5*o[0]/7)**2-(p[4]/7)**2); e = exact(*p, s, bvp); mb = np.minimum(mb, e-o[2:]); ub = min(ub, o[0]-Uex(p[0], p[1], p[4]))
print('boxes: U(box)-U(point) >= %.1e; exact(point) minus bound(box), smallest:' % ub, ' '.join('%s %.1e' % z for z in zip(names, mb)))
# comparison with the constructor's functions at points (o[0]: first inequality, o[1]: cases, o[2]: U)
bad = 0; d1 = []
for it in range(300):
    t = rng.random()*.3; c = 1-(1+5/16-t)/6*rng.random(); y, h = rng.random(2); mu = .3*rng.random(); o = own([c, c, t, t, y, y, h, h, mu, mu], .9); r = (ctypes.c_double*3)(); Cn.evalb(7, *[ctypes.c_double(z) for z in (c, t, y, h, mu, o[1])], r)
    d1.append((o[2:7].max()+max(o[12], o[14], o[15])-r[0], o[0]-r[2]))
d1 = np.array(d1); print('own minus constructor: first inequality in [%.1e, %.1e], U in [%.1e, %.1e]' % (d1[:, 0].min(), d1[:, 0].max(), d1[:, 1].min(), d1[:, 1].max()))
