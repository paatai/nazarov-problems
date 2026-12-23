# Independent numerical sanity checks (no proof uses them).
import numpy as np
from mpmath import mp, mpf, hyp2f1, sin, cos, quad, diff, findroot, pi, log, tan
mp.dps = 25
def p(m, nu, th): return sin(th)**m * hyp2f1(m-nu, m+nu+1, m+1, sin(th/2)**2)
def exps(m, g, n):                       # first n roots nu of p_{m,nu}(g)=0
    out, nu, step = [], mpf(m)+mpf('0.001'), mpf('0.05')
    a = p(m, nu, g)
    while len(out) < n:
        b = p(m, nu+step, g)
        if a*b < 0: out.append(findroot(lambda x: p(m, x, g), (nu, nu+step), solver='anderson', tol=1e-18))
        nu += step; a = b
    return out
print('nu_{m,j}(pi/2) = m+2j+1:', [[mp.nstr(x, 8) for x in exps(m, pi/2, 3)] for m in (0, 1, 3)])
print('derivative formula of (C1) and the identity in Remark 9.3:')
for m, j, g in ((0, 2, pi/2-mpf('0.1')), (3, 1, pi/2+mpf('0.15')), (5, 0, pi/2-mpf('0.2'))):
    nu = exps(m, g, j+1)[j]; h = mpf('1e-6')
    d_num = (findroot(lambda x: p(m, x, g+h), nu)-findroot(lambda x: p(m, x, g-h), nu))/(2*h)
    dp = diff(lambda t: p(m, nu, t), g)
    I0 = quad(lambda t: p(m, nu, t)**2*sin(t), [0, g/3, 2*g/3, g]); I1 = quad(lambda t: p(m, nu, t)**2*sin(t)*cos(t), [0, g/3, 2*g/3, g])
    print((m, j), mp.nstr(nu, 8), mp.nstr(d_num, 10), mp.nstr(-sin(g)*dp**2/((2*nu+1)*I0), 10), '|', mp.nstr(sin(g)**2*dp**2, 10), mp.nstr(2*nu*(nu+1)*I1, 10))
print('order of zonal and sectoral exponents (Lemma 2.2), delta=0.1:')
for j in (2, 5, 10, 14, 20):
    g = pi/2-mpf('0.1'); G = pi/2+mpf('0.1')
    print(j, 'closed: Z', mp.nstr(exps(0, g, j+1)[j], 7), 'S', mp.nstr(exps(2*j+1, g, 1)[0], 7), '| open: S', mp.nstr(exps(2*j+1, G, 1)[0], 7), "Z'", mp.nstr(exps(0, G, j+2)[j+1], 7))
# multiplier bounds in Lemma 6.4, Step 3
worst = np.zeros(5)
for d in (2, 3, 4, 7):
    for k in list(range(1, 30))+[100, 1000]:
        kap = k+.5; n = np.arange(1, 4*k+40)[:, None]; xi = np.concatenate([np.linspace(0, 5, 101), np.geomspace(5, 50*kap+50, 200)])[None, :]
        K = np.abs((1j*xi+kap-n)*(1j*xi+kap+n+d-2))
        v = [np.abs(1j*xi+kap+d-2)/K, np.sqrt(n*(n+d-2))/K, xi/K, 1/K, (2*kap+d-2)/K]
        worst = np.maximum(worst, [x.max() for x in v])
print('multiplier suprema (bounds 4, 2, 1/2, 1, 4):', worst.round(4))
# pseudoconvexity of the weight in Proposition 7.5
rng = np.random.default_rng(1); bad = -9
for d in (2, 3, 5):
    for c in (1., .3):
        kap = c*c/576; kp = kap/8; rho = 4e4/c**2; eps = 25/(c*rho)
        for _ in range(4000):
            X = rng.uniform(.9, 1.1); xp = rng.normal(size=d-1); xp *= eps*rng.uniform()/np.linalg.norm(xp)
            x = np.append(xp, X+rng.uniform(-.125, .125)); r2 = x@x; D = np.diag([1.]*(d-1)+[0.]); E = np.diag([0.]*(d-1)+[1.])
            Hs = (np.eye(d)-2*np.outer(x, x)/r2)/r2-2*kap*D+2*kp*E; g = x/r2-2*kap*np.append(xp, 0); g[-1] += 2*kp*(x[-1]-X); nu = g/np.linalg.norm(g)
            z = rng.normal(size=d); z -= (z@nu)*nu; z /= np.linalg.norm(z); bad = max(bad, (nu@Hs@nu+z@Hs@z)/kap)
print('max of (phi\'\'(nu,nu)+phi\'\'(xi,xi))/kappa (must be <= -1):', round(bad, 4))
