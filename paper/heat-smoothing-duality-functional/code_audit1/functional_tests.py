# Curated by Paata Ivanisvili
# Own tests of Section 3 on small cubes: convexity for f>=0, M_f'(0), M_f''(0), (3.1), characters m=6, the bound of Section 3.6
import numpy as np, itertools
from math import log, sqrt, pi, comb, factorial
rng = np.random.default_rng(8)
def cube(n):
    X = np.array(list(itertools.product([1, -1], repeat=n))); W = np.array([[np.prod(x[[i for i in range(n) if S >> i & 1]]) for S in range(2**n)] for x in X]); d = np.array([bin(S).count("1") for S in range(2**n)]); return X, W, d
def P(W, d, s): return (W*np.exp(-s*d)) @ W.T/len(d)
def Mf(f, W, d, s, al, starts=6, u0=None):
    A = P(W, d, s); n = len(f); best = -9; cand = [np.abs(f)**(1/(1-al))+1e-9]+([u0] if u0 is not None else [])+[np.abs(rng.normal(size=n)) for _ in range(starts)]
    for u in cand:
        u = u/sqrt((u*u).mean())
        for _ in range(400):
            U = A @ u; g = A @ (f*U**al); val = sqrt((g*g).mean())
            G = A @ (f*(A @ (g/val))*al*np.maximum(U, 1e-300)**(al-1)); un = np.maximum(G, 0)      # stationary: u ~ P(f U^{al-1} P v)_+
            if un.max() <= 0: break
            un /= sqrt((un*un).mean()); un = .5*un+.5*u; un /= sqrt((un*un).mean())
            if np.abs(un-u).max() < 1e-13: break
            u = un
        U = A @ u; g = A @ (f*U**al); best = max(best, log(sqrt((g*g).mean())))
    return best
X, W, d = cube(3); N = (W*d) @ W.T/8; worst = 9; e1 = e2 = 0
for it in range(25):
    al = rng.uniform(.1, .9); f = np.abs(rng.normal(size=8))*rng.choice([0, 1, 1], 8)*10.**rng.uniform(-2, 1, 8)
    if f.max() == 0: continue
    v = [Mf(f, W, d, .15*k, al, 3) for k in range(9)]; worst = min(worst, min(v[k+1]+v[k-1]-2*v[k] for k in range(1, 8)))
print("f>=0: smallest second difference %.2e" % worst)
for it in range(12):
    al = rng.uniform(.2, .8); p = 2/(1-al); f = rng.normal(size=8); f += .3*np.sign(f); f /= (np.abs(f)**p).mean()**(1/p)
    r = np.abs(f)**(p/2); s = np.sign(f); mu = r*r/8; E = al*(N @ r)/r+s*(N @ (s*r))/r; m1 = (mu*E).sum(); V = (mu*E*E).sum()-m1**2
    h = 2e-3/max(1, np.abs(E).max()); a, b = Mf(f, W, d, h, al, 0), Mf(f, W, d, 2*h, al, 0); e1 = max(e1, abs((4*a-b)/(2*h)+m1)/max(1, m1)); e2 = max(e2, abs((b-2*a)/h**2-2/(1-al)*V)/max(1, 2/(1-al)*V))
print("M'(0), M''(0): largest relative errors %.1e %.1e" % (e1, e2))
q = 0
for it in range(200000):
    p = rng.uniform(2, 30); a, b = rng.normal(size=2)*10.**rng.uniform(-2, 0, 2); al = 1-2/p; ph = lambda t: abs(t)**(p/2)*np.sign(t)
    L = (ph(a)-ph(b))**2+al*(abs(ph(a))-abs(ph(b)))**2; R = p/2*(abs(a)**(p-2)*a-abs(b)**(p-2)*b)*(a-b); q = max(q, L/R if R > 0 else 0)
print("(3.1): largest quotient left/right %.6f" % q)
X, W, d = cube(6); f = X.prod(1).astype(float); u = np.where(np.abs(X.sum(1)) == 6, 1., 0.)
for s in (1., 2., 3., 4.):
    A = P(W, d, s); uu = u/sqrt((u*u).mean()); g = A @ (f*(A @ uu)**.5); print("m=6,p=4,sigma=%.0f: log||P(f(Pu)^a)||+6 sigma = %.4f (log L_6 = %.4f)" % (s, log(sqrt((g*g).mean()))+6*s, .5*log(725/64*2**-2.5)))
bad = 0
for m in (2, 6, 10, 20, 50):
    k = np.arange(m+1); w = np.array([comb(m, int(j)) for j in k])/2.**m; S = m-2*k; sg = (-1.)**k
    for s in np.linspace(1/m, 1, 7):
        K = 1+int(np.ceil(sqrt(m*s)-1e-12)); ph = pi/2/K; tt = np.arctan(np.exp(s)*np.tan(ph)); lam = np.hypot(np.cos(tt), np.exp(-s)*np.sin(tt)); al = .5
        U = 1-lam**m*np.cos(ph*S); val = -(-1)**(m//2)*(w*sg*U**al).sum(); b = [1.]; 
        for i in range(1, K+1): b.append(b[-1]*abs((al-i+1)/i))
        bad += val < b[K]*2**(1-K)*lam**(m*K)*(1-1e-6)-1e-13; bad += -m*K*np.log(lam) > 8*m*s/K+1e-9
print("Section 3.6: violations", bad)
