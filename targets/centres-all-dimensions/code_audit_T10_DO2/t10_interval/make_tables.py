# Curated by Paata Ivanisvili
# N121 audit of Theorem 10: rigorous tables (ball arithmetic) for own_t10.cpp. Every number is written as an interval [lo,hi] of doubles.
import math
from flint import arb, fmpq, ctx
ctx.prec = 120
pi = arb.pi(); INF = float('inf')
def lo(x):
    f = float(x.lower()); return math.nextafter(f, -INF)
def hi(x):
    f = float(x.upper()); return math.nextafter(f, INF)
def iv(x): return '{%s,%s}' % (lo(x).hex(), hi(x).hex())
def arr(name, L, dim=''):
    out.append('static const D2 %s%s={%s};' % (name, dim or '[%d]' % len(L), ','.join(iv(x) for x in L)))
out = ['// Curated by Paata Ivanisvili', '// tables for own_t10.cpp, made by make_tables.py (ball arithmetic, 120 bits)', 'struct D2{double lo,hi;};']
erf = lambda x: x.erf()
s2 = arb(2).sqrt()
P3 = lambda X: erf(X/s2) - (2/pi).sqrt()*X*(-X*X/2).exp()          # P(|G_3| <= X)
phi = lambda x: (-x*x/2).exp()/(2*pi).sqrt()
Phi = lambda x: (1+erf(x/s2))/2
# constants for d = 7 : gamma_7 = 5/16, E_6, E_5
E = lambda k: s2*(arb(fmpq(k+1, 2))).gamma()/(arb(fmpq(k, 2))).gamma()
g7 = (arb(fmpq(7, 2))).gamma()/(pi.sqrt()*arb(4).gamma())
print('gamma_7 =', g7, 'E_6 =', E(6), 'E_5 =', E(5))
arr('K_EPS1', [E(6)*6/7]); arr('K_EPS2', [E(5)*5/7]); arr('K_S2PI', [(2/pi).sqrt()]); arr('K_SPI2', [(pi/2).sqrt()]); arr('K_PI2', [pi/2])
# (T1) psi-cells for means over psi in [0,pi/2] of functions F(a(psi)), F concave, a affine in cos^2 psi
N1 = 64; h = pi/2/N1; q = [((h*i).cos())**2 for i in range(N1+1)]; q[0] = arb(1); q[N1] = arb(0)
I2 = lambda x: x/2+(2*x).sin()/4                                       # primitive of cos^2
w0, w1 = [], []
for i in range(N1):
    a, b = h*i, h*(i+1); w = (q[i]*h-(I2(b)-I2(a)))/(q[i]-q[i+1]); w1.append(w*2/pi); w0.append((h-w)*2/pi)
Om = [w0[0]]+[w0[i]+w1[i-1] for i in range(1, N1)]+[w1[N1-1]]
print('sum of weights', sum(Om, arb(0)))
out.append('static const int N1=%d;' % N1); arr('T_Q', q); arr('T_OM', Om)
# (T2) phi-cells
N2 = 96; h2 = pi/2/N2
sn = [(h2*i).sin() for i in range(N2+1)]; cs = [(h2*i).cos() for i in range(N2+1)]; sn[0] = arb(0); cs[N2] = arb(0); sn[N2] = arb(1); cs[0] = arb(1)
out.append('static const int N2=%d;' % N2); arr('T_S2', [x*x for x in sn]); arr('T_C2', [x*x for x in cs])
arr('T_DS', [sn[i+1]-sn[i] for i in range(N2)]); arr('T_DC', [cs[i]-cs[i+1] for i in range(N2)]); arr('T_DPHI', [h2])
# thresholds tau_0 (index NT0-1 means tau_0 = infinity: P3 = 1), lower bounds of the weights by monotone subcells
T0 = [arb(fmpq(k, 10)) for k in range(0, 31)]; NT0 = len(T0); M = 60
WC, W0, W1 = [], [], []
for T in T0:
    for i in range(N2):
        a = h2*i; k = h2/M; sc, s0, s1 = arb(0), arb(0), arb(0)
        for j in range(M):
            x = a+k*j; y = a+k*(j+1); p = P3(T/x.cos()) if T > 0 else arb(0)      # increasing in phi: value at the left end is a lower bound
            p = arb(max(0.0, lo(p)))
            sc += p*(y.sin()-x.sin()); l1 = (arb(j)+arb(1)/2)/M; s1 += p*k*l1; s0 += p*k*(1-l1)
        WC.append(sc); W0.append(s0); W1.append(s1)
out.append('static const int NT0=%d;' % NT0)
arr('T_WC', WC, '[%d]' % len(WC)); arr('T_W0', W0, '[%d]' % len(W0)); arr('T_W1', W1, '[%d]' % len(W1))
arr('T_T0', T0)
# (T3),(T4) grid X_g = g/20, g = 0..160 : P3, 1-exp(-X^2/2), phi, Phi
NG = 161; X = [arb(fmpq(g, 20)) for g in range(NG)]
out.append('static const int NG=%d; static const double HG=20;' % NG)
arr('T_P3', [P3(x) for x in X]); arr('T_EG', [1-(-x*x/2).exp() for x in X]); arr('T_PHI', [phi(x) for x in X]); arr('T_CPHI', [Phi(x) for x in X])
# (T5) arctan at i/2048
NA = 2048
out.append('static const int NA=%d;' % NA); arr('T_AT', [arb(fmpq(i, NA)).atan() for i in range(NA+1)])
open('tables.h', 'w').write('\n'.join(out)+'\n')
print('ok')
