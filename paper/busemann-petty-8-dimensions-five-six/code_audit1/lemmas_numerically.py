# Curated by Paata Ivanisvili
# Floating point tests (evidence only) of formulas that have a proof in the text: Lemma 4.1 with (4.3), (4.4), Lemma 6.4, Proposition 8.1, Lemma 8.2, Lemma 8.3.
import numpy as np, math
rng = np.random.default_rng(3)
# --- (4.3), (4.4): antiderivatives of (k(x) x^{n-3})^{1/2}, k = r1/(r1+x)
om = {5: lambda x, r: math.sqrt(r)*(2/3*(x+r)**1.5-2*r*np.sqrt(x+r)), 6: lambda x, r: math.sqrt(r)*(np.sqrt(x*(x+r))*(x/2-3*r/4)+3*r*r/4*np.log((np.sqrt(x)+np.sqrt(x+r))/math.sqrt(r)))}
for n in (5, 6):
    e = 0
    for r in (.3, .6, .9, 1.4):
        x = np.linspace(.2, 5, 2001); d = (om[n](x+1e-5, r)-om[n](x-1e-5, r))/2e-5; e = max(e, abs(d-np.sqrt(r/(r+x)*x**(n-3))).max())
    print('n = %d: largest error of the derivative of the antiderivative %.1e' % (n, e))
# --- Lemma 4.1, last statement: v-1-k(v^2-1) >= 0 for r1 <= r0, 1 <= v <= max(1, x/r0)
x = rng.uniform(.01, 9, 3*10**5); r0 = rng.uniform(.01, 3, 3*10**5); r1 = r0*rng.uniform(0, 1, 3*10**5); v = 1+rng.uniform(0, 1, 3*10**5)*np.maximum(x/r0-1, 0); print('Lemma 4.1, g = 0: minimum', (v-1-r1/(r1+x)*(v*v-1)).min())
# --- Lemma 6.4
m1 = m2 = 9; me = 0
for n in range(3, 13):
    C = (n+1)/2*np.exp(rng.exponential(1, 3*10**5)); xi = rng.exponential(.1, 3*10**5)*rng.choice([1, 10], 3*10**5); v = np.abs(1+rng.normal(0, .3, 3*10**5)*rng.choice([1, .1, .01], 3*10**5))+1e-9; X = 1+xi
    m1 = min(m1, (C*(v-1)**2-v**(n+1)*(1-X)-(1-X**-n)/n-xi**2*((n+1)/2*(1-(n+1)/2/C)-(n+1)*(n+2)/6*xi)).min())
    X = np.exp(rng.normal(0, .5, 3*10**5)); s = sum(i*v**(i-1) for i in range(1, n+1))/n; m2 = min(m2, ((v-1)**2*s-v**(n+1)*(1-X)-(1-X**-n)/n).min()); ok = v > .3; me = max(me, abs((v-1)**2*s-v**(n+1)*(1-1/v)-(1-v**n)/n)[ok].max())
print('Lemma 6.4: minimum of left side - right side %.1e; (6.5): minimum of right side - left side %.1e, largest error for x = 1/v %.1e' % (m1, m2, me))
# --- Proposition 8.1 on bodies of revolution with h = c(1 + sum a_k cos^k(phi)), phi = angle to the axis (also bodies that are not symmetric); principal radii h+h'' and h+h' cot(phi)
N = 6000; ph = (np.arange(N)+.5)*math.pi/N; c, s = np.cos(ph), np.sin(ph); w1 = w2 = 9; cnt = 0
for n in (3, 4, 5, 6, 9, 20):
    W = s**(n-2); W = W/W.sum(); E = lambda f: (f*W).sum()
    for _ in range(120):
        a = rng.normal(0, 1, 8)*rng.choice([.3, .1, .03, .01])/np.arange(1, 9)**2; k = np.arange(1, 9)[:, None]
        h = 1+(a[:, None]*c**k).sum(0); h1 = (a[:, None]*k*c**(k-1)*(-s)).sum(0); h2 = (a[:, None]*(k*(k-1)*np.where(k >= 2, c**np.maximum(k-2, 0), 0)*s*s-k*c**k)).sum(0); m = E(h); h, h1, h2 = h/m, h1/m, h2/m
        R1, R2 = h+h2, h+h1*c/s
        if R1.min() <= 0 or R2.min() <= 0 or h.min() <= 0: continue
        f = R1*R2**(n-2); u = h-1; mu = -E(u*f)/E(f); vol = E(h*f); cnt += 1
        w1 = min(w1, (n-1)*mu-E(h1**2)+(n-1)*E(u*u)); w2 = min(w2, vol-(1-mu)**n)
print('Proposition 8.1: %d bodies; smallest differences in (8.1): %.1e, %.1e' % (cnt, w1, w2))
# --- Lemma 8.2: E W_tau by the one-dimensional integral, E |W'_tau| by Monte Carlo; quotient bound/value for the two inequalities
q1 = q2 = 9; T = np.linspace(-40, 40, 8001); y = np.exp(T)
for n in (3, 4, 5, 8, 15):
    wt = y**.5*(1+y)**(-n/2); wt /= wt.sum(); Z = rng.standard_normal((60000, n)); Z /= np.linalg.norm(Z, axis=1)[:, None]
    print('  n = %d: mean of y/(1+y)^2 = %.10f, (n-1)/(n(n+2)) = %.10f' % (n, (wt*y/(1+y)**2).sum(), (n-1)/n/(n+2)))
    for _ in range(12):
        l = rng.normal(0, 1, n); l -= l.mean(); l *= rng.choice([.01, .05, .1, .3, 1])/np.linalg.norm(l); H = np.linalg.norm(l); t = rng.uniform(.05, 1)
        P = lambda t: (wt*np.exp(-.5*sum(np.log((1+y*math.exp(2*t*b))/(1+y)) for b in l))).sum()
        d = (P(t+1e-4)-P(t-1e-4))/2e-4; q1 = min(q1, -d/(2*t*H*H*(n-1)/n/(n+2)*math.exp(-2*H-.25*math.exp(2*H)*H*H)))
        e = np.exp(2*t*l); D = np.abs((Z*Z)@(l*e))*((Z*Z)@e)**-1.5; q2 = min(q2, math.exp(5*H)*(1+H*H)*H*math.sqrt(2/n/(n+2))/D.mean())
print('Lemma 8.2: smallest quotient left/right in the first inequality %.4f, right/left in the second one %.4f (both must be >= 1)' % (q1, q2))
# --- Lemma 8.3 in R^3: T is found by maximization of the function F of the proof
from scipy.optimize import minimize
n = 3; mats = []
zz, wz = np.polynomial.legendre.leggauss(60); az = (np.arange(120)+.5)*2*math.pi/120; ZZ, AA = np.meshgrid(zz, az, indexing='ij'); SS = np.sqrt(1-ZZ**2); Z = np.stack([SS*np.cos(AA), SS*np.sin(AA), ZZ], -1).reshape(-1, 3); wq = np.repeat(wz, 120)/240   # product quadrature on S^2 (a Monte Carlo sample is too coarse here, because eps is of the size of its error)
def basis():
    B = []
    for i in range(n):
        for j in range(i): M = np.zeros((n, n)); M[i, j] = M[j, i] = 1/math.sqrt(2); B.append(M)
    B.append(np.diag([1, -1, 0])/math.sqrt(2)); B.append(np.diag([1, 1, -2])/math.sqrt(6)); return B
B = basis()
def ex(H): a, V = np.linalg.eigh(H); return (V*np.exp(a))@V.T
eps = 1/27/(n+1); worst = dg = 0
for it in range(40):
    A = rng.standard_normal((6, n)); A /= np.linalg.norm(A, axis=1)[:, None]; b = rng.choice([-1, 1], 6)
    g = sum(bi*(Z@ai)**2 for ai, bi in zip(A, b))+.5*sum((Z@ai)**4 for ai in A); rho = 1+eps*(g-g.min())/(g.max()-g.min()); psi = rho**(n-1)   # star body with the same bounds; convexity is not used in the proof of the lemma
    F = lambda z: -((psi/np.linalg.norm(Z@ex(sum(zi*M for zi, M in zip(z, B))), axis=1))@wq); F0 = F(np.zeros(5)); r = minimize(lambda z: 1e6*(F(z)-F0), np.zeros(5), method='BFGS', options={'gtol': 1e-9}); T = ex(sum(zi*M for zi, M in zip(r.x, B)))
    q = rho*np.linalg.norm(Z@T, axis=1)                    # rho_{TK}(Tw/|Tw|) = rho_K(w)|Tw|
    worst = max(worst, math.log(q.max()/q.min())/(eps*(.556*n+1.556))); mats.append(np.linalg.norm(r.x)); th = Z@T; th /= np.linalg.norm(th, axis=1)[:, None]; dens = np.linalg.norm(Z@T, axis=1)**-n; dg = max(dg, max(abs(((q**(n-1))*np.einsum('ij,jk,ik->i', th, M, th)*dens)@wq) for M in B))
print('Lemma 8.3, n = 3, eps = 1/108, 40 star bodies: largest log(quotient)/(eps(0.556n+1.556)) = %.4f (must be <= 1); largest |H_0|/(eps(n+1)) = %.4f (bound 0.556/sqrt 2 = 0.3932)' % (worst, max(mats)/eps/(n+1)))
print('   largest component of rho_{TK}^{n-1} of degree 2 (must be 0): %.1e' % dg)
