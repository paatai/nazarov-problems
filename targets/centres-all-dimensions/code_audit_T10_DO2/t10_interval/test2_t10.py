# Curated by Paata Ivanisvili
# N121 audit of Theorem 10: (1) the cases with a negative difference in test_t10.py again, with scipy quad and break points; (2) J(chi) of HIGHER_2.md (Lemmas 1.4, 1.5)
import ctypes, numpy as np, math
from scipy.integrate import quad
L = ctypes.CDLL('./libown.so'); rng = np.random.default_rng(11)
def own(v, s):
    c, t, y, h, mu = v; o = (ctypes.c_double*17)(); L.bounds((ctypes.c_double*10)(c, c, t, t, y, y, h, h, mu, mu), ctypes.c_double(s), o); return o[:]
pos = lambda z: math.sqrt(z) if z > 0 else 0.
def I2(K, e, R, V):      # (1/2) int max(K cos, e cos + sqrt(R sin^2 - V cos^2)_+)
    if R <= 1e-12: return .5*K
    x1 = math.atan(math.sqrt(V/R)); x2 = math.atan(math.sqrt((V+(K-e)**2)/R)); f = lambda p: max(K*math.cos(p), e*math.cos(p)+pos(R*math.sin(p)**2-V*math.cos(p)**2))
    return .5*(quad(f, 0, x2, points=[x1] if 0 < x1 < x2 else None, epsabs=1e-13, limit=200)[0]+quad(f, x2, math.pi/2, epsabs=1e-13, limit=200)[0])
mn = 9
for it in range(3000):
    t = rng.random()*.99*(rng.random() if it % 2 else 1); c = 1-(1+5/16-t)/6*rng.random(); y, h = rng.random(2); mu = .38*rng.random(); s = .5+.5*rng.random(); th = t*y; m2 = h*h*t*t*(1-y*y); o = own((c, t, y, h, mu), s)
    for i, k in enumerate([0, .25, .5, .75, 1.]):
        R2 = max(0, 1-th+k*th*(y-t)-k*k*m2); V = max(0, th-k*th*(y-t)-k*k*th*th); mn = min(mn, I2(t, k*th, R2, V)-o[2+i])
    mn = min(mn, I2(c, 0, 1-th, th)-o[12])
print('J_kappa, A: exact (adaptive quadrature) minus own lower bound >= %.1e' % mn)
def J(x): s, k = math.sin(x/2), math.cos(x/2); return .5*(1+s+k+k*k*math.atanh(s)-s*s*math.atanh(k)) if 0 < x < math.pi else 1
def Jd(x):
    f = lambda b, a: max(abs(b), abs(a))+abs(a)+(math.copysign(1, b)*a*max(0, math.log(abs(b)/abs(a))) if a and b else 0)
    N = 200000; h = 2*math.pi/N; return sum(f(math.cos((i+.5)*h-x), math.cos((i+.5)*h)) for i in range(N))*h/8
print('J closed form minus integral:', ['%.1e' % (J(x)-Jd(x)) for x in (.3, 1., 1.7, 2.5, 3.)])
X = np.linspace(1e-6, math.pi-1e-6, 200001); print('min (J-1)/sin^2 = %.4f; min over chi<=pi/2 of (J-1)/sin = %.4f' % (min((J(x)-1)/math.sin(x)**2 for x in X), min((J(x)-1)/math.sin(x) for x in X[X <= math.pi/2])))
