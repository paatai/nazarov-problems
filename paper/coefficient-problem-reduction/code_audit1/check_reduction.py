# Curated by Paata Ivanisvili
# Checks for paper/coefficient-problem-reduction: Section 2.1 constants, Lemma 5.1, one step of Lemma 5.2, Section 5.3, Proposition 9.
import math
import mpmath as mp
import numpy as np
mp.mp.dps = 60
rng = np.random.default_rng(7)
# Section 2.1
b = np.linspace(1e-9, .125, 200001); r = 1+b
print('2.1:', (r**2+b/2 <= 1+3*b).all(), (np.sqrt(1+3*b) <= 1+1.5*b).all(), ((1-b)-(1-4*b)*(1+1.5*b) >= b-1e-15).all(), (1-r**-2 >= 1.5*b).all(), (np.sqrt(2/(3*b))/b <= (4*b)**-1.5*8+1e-6).all())
def f(x, T, e):
    p = T-16*e; x = np.asarray(x, float)
    return np.where(x >= T, 0, np.where(x >= p, (T-x)**2/(2*e), 128*e+16*(p-x)-8*(p-x)**2))
def fm(x, T, e):
    p = T-16*e
    return mp.mpf(0) if x >= T else ((T-x)**2/(2*e) if x >= p else 128*e+16*(p-x)-8*(p-x)**2)
def ratio_exact(x, h, T, e):
    x, h, T, e = map(mp.mpf, (float(x), float(h), float(T), float(e)))
    return (fm(abs(x+h), T, e)+fm(abs(x-h), T, e)-2*fm(abs(x), T, e))/(h*h/e)
wa = wb = -np.inf; wfloat = -np.inf
for _ in range(4000):
    e = 10**rng.uniform(-6, math.log10(1/32)); T = rng.uniform(17*e, 1); p = T-16*e
    x = rng.uniform(-1.5, 1.5, 500); h = rng.uniform(-1.5, 1.5, 500)*10**rng.uniform(-4, 0, 500)
    q = (f(abs(x+h), T, e)+f(abs(x-h), T, e)-2*f(abs(x), T, e))/(h*h/e+1e-300)
    wfloat = max(wfloat, q.max())
    for i in np.argsort(-q)[:6]: wa = max(wa, ratio_exact(x[i], h[i], T, e))   # floating point is useless for tiny h: decide in 60 digits
    x = rng.uniform(0, p, 500); h = p-x; h1 = np.abs(h+rng.normal(size=500)*10**rng.uniform(-5, .3, 500)); d = h1-h
    L = .5*(f(abs(x+h1), T, e)+f(abs(x-h1), T, e)); R = f(x, T, e)-4*h*h+(1/(2*e)+16)*d*d
    wb = max(wb, (L-R).max())
print('5.1(a) max ratio %.12f in 60 digits (<=1; floating point gave %.1f), 5.1(b) max excess %.2e (<=0)' % (float(wa), wfloat, wb))
# one step: adversarial v with sum (|v|-b)^2 <= 2 eps E; is min(Phi(w+v),Phi(w-v)) <= Phi(w)-2E ?
worst = -np.inf
for _ in range(3000):
    m = int(rng.integers(2, 12)); e = 10**rng.uniform(-4, math.log10(1/32)); T = rng.uniform(17*e, 1); p = T-16*e
    a = np.abs(rng.normal(size=m)); a /= np.linalg.norm(a); x = rng.uniform(0, 1.3*T, m); w = a*x*rng.choice([-1, 1], m)
    h = np.maximum(p-x, 0); bb = a*h; E = (bb**2).sum()
    if E == 0: continue
    Phi = lambda u: (a*a*f(abs(u)/a, T, e)).sum()
    best = -np.inf; g = rng.normal(size=m); s = rng.choice([-1, 1], m)
    for it in range(60):
        g2 = g+rng.normal(size=m)*.3 if it else g; s2 = s*np.where(rng.random(m) < .15, -1, 1) if it else s
        q = g2/np.linalg.norm(g2)*math.sqrt(2*e*E); v = s2*np.maximum(bb+q, 0)
        val = (min(Phi(w+v), Phi(w-v))-Phi(w)+2*E)/E
        if val > best: best, g, s = val, g2, s2
    worst = max(worst, best)
print('5.2 one step: max of (min Phi(w+-v)-Phi(w)+2E)/E = %.4f (<=0)' % worst)
e = 2.0**-60; lr = math.log(32*e)
print('5.3:', 12*math.log(2)+lr/4 <= 0, 1.25**10, (1.25**10)*lr <= 8*math.log(e), 6*sum(math.exp(lr*1.25**k/4) for k in range(12)) <= 1, .75-10*(1/64+16*e) >= .5, 34/math.log(1.25), 5*math.sqrt(2)*math.exp(34*e))
# Proposition 9
ok = True; mn = 9e9
for eta in (.5, .4, .3, .2, .1, .05, .02):
    for Lam in (1, 1.3, 2, 5, 20, 100):
        th = eta/4; t0 = 4*Lam; n = 1
        while t0*(1-th)**n >= 1: n += 1
        ok &= n <= 4/eta*math.log(4*Lam)+1 and t0*(1-th)**n >= 7/8
        ka = eta**2/(96*Lam**2); lm = 2*mp.mpf(4*Lam)**(mp.mpf(2.8)/eta)*mp.log(80*Lam/eta)+1
        lp = mp.log(mp.mpf(1)/32)
        for k in range(1, n):
            lp = 2*lp+mp.log(ka/2)
        ok &= lm+lp >= 1; mn = min(mn, lm+lp)
        ok &= 2*(2*eta/7)**2+eta**2/6 <= eta**2 and 16/7*Lam*math.sqrt(ka) <= .5 and 2*ka/16 <= .25 and 2*(th/(1-th))**2 <= 2*(2*eta/7)**2+1e-15
print('Prop. 9 constants:', ok, 'min of ln(m p_n) = %.3g (>=1)' % float(mn))
