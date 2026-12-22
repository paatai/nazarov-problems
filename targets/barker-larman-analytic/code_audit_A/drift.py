# Curated by Paata Ivanisvili
# Hostile audit A, test 4: the constant in (4.6)/(4.2). Loop y = p(T), T = kappa x/2 - c (sigma/3) delta tan(beta)(p(kappa x/2)-varpi/2), residual of (2.1)
# with phi_0, measured by sup|residual|/omega^2 on the line Im x = -0.03/delta. If c=1 is right the residual is O(delta^4), otherwise O(delta^3).
import numpy as np
LD = np.longdouble; PI = LD('3.14159265358979323846264338327950288')
def res(N, p, sg, d, c):
    b = PI*p/N; tb = np.tan(b); per = 2*PI/N; k = 2*np.arcsinh(d); x = np.linspace(-8/float(k), 8/float(k), 4001).astype(LD)-1j*LD('.03')/d
    pp = lambda T: LD(4)/N*np.arctan(np.exp(-2*T)); y = lambda x: pp(k*x/2-c*LD(sg)/3*d*tb*(pp(k*x/2)-per/2)); G = lambda t: 2*np.tan(t/2)/(1-sg*tb*np.tan(t/2))
    e = G(y(x+1)-y(x))-G(y(x)-y(x-1))-4*d**2/N*np.sin(N*y(x)); return float(np.abs(e*np.cosh(k*x.real)**2).max())
for N, p in ((4, 1), (6, 1), (8, 3), (10, 3)):
    for sg in (1, -1):
        row = []
        for c in (LD(1), LD('.9'), LD(0), LD(-1)):
            r = [res(N, p, sg, LD(1)/2**j/10, c) for j in range(4)]; row.append('c=%4.1f: order %.2f %.2f %.2f' % (float(c), *[np.log2(r[i]/r[i+1]) for i in range(3)]))
        print('(%d,%d) sigma=%+d  ' % (N, p, sg) + ' | '.join(row))
