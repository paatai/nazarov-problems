# Curated by Paata Ivanisvili
# Tests for paper/turan-measurable-gaps: Lemma 3.2 (Goluzin), Lemma 4.1 (compression), Theorems 1.1, 1.2 with the factor c_n(r).
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.optimize import linprog
rng = np.random.default_rng(129)
# --- Lemma 3.2: G(z) = z/(1-e z)^2 (Koebe, rotated, e = unimodular), F = log((G(z)-G(w))/(z-w)) = log((1-e^2 z w)/((1-ez)^2(1-ew)^2))
worst = 0
for _ in range(20000):
    k = rng.integers(2,5); z = np.sqrt(rng.random(k))*.97*np.exp(2j*np.pi*rng.random(k)); e = np.exp(2j*np.pi*rng.random())
    g = rng.normal(size=k)+1j*rng.normal(size=k); g -= g.mean(); d = rng.normal(size=k)+1j*rng.normal(size=k); d -= d.mean()
    F = np.log(1-e*e*np.outer(z,z))-2*np.log(1-e*z)[:,None]-2*np.log(1-e*z)[None,:]
    Q = lambda v: (np.outer(v,v.conj())*-np.log(1-np.outer(z,z.conj()))).sum().real
    worst = max(worst, abs(g @ F @ d)/np.sqrt(Q(g)*Q(d)))
print('Goluzin: largest quotient left/right side %.6f'%worst); assert worst < 1+1e-9
# --- Lemma 4.1
def lag(lam,t,x):                                   # |l_j(x;t)| for all j
    return np.abs(np.linalg.solve(np.exp(1j*np.outer(lam,t)), np.exp(1j*lam*x)))
bad = 0; N = 0; m = 1e9
for _ in range(20000):
    n = rng.integers(2,7); sym = rng.random()<.5; h = 3.1 if sym else 2.19
    gaps = h*rng.random(n-1)**rng.choice([.2,1,3])+1e-2
    if sym: gaps = (gaps+gaps[::-1])/2
    gaps = np.minimum(gaps,h); lam = np.r_[0,np.cumsum(gaps)]; lam -= lam.mean() if not sym else (lam[0]+lam[-1])/2
    s = np.sort(rng.random(2*n+2)); t = s[1:2*n+1:2]; x = 1.0; tp = np.cumsum(np.r_[t[0]*rng.random(), np.diff(t)*rng.random(n-1)]); dl = t-tp
    if np.min(np.diff(tp)) < 5e-3: continue
    A = lag(lam,t,x); B = np.array([lag(lam,tp,x-dl[j])[j] for j in range(n)]); N += 1; q = np.min(B/A); m = min(m,q); bad += q < 1-1e-6
print('compression lemma: %d cases, violations %d, smallest quotient %.6f'%(N,bad,m)); assert bad == 0
# --- Theorems 1.1, 1.2: best constant for a fixed point x by linear programming
def cn(n,r): return np.sqrt(sum((2*k+1)*Lg.legval(2*r-1,[0]*k+[1])**2 for k in range(n)))
def best(lam,E,x,K=24):
    T = np.concatenate([np.linspace(a,b,45) for a,b in E]); V = np.exp(1j*np.outer(T,lam)); ph = np.exp(-2j*np.pi*np.arange(K)/K)
    M = np.vstack([np.hstack([(p*V).real,-(p*V).imag]) for p in ph]); w = np.exp(1j*lam*x)
    r = linprog(-np.r_[w.real,-w.imag], A_ub=M, b_ub=np.ones(len(M)), bounds=[(None,None)]*(2*len(lam)), method='highs'); return -r.fun*np.cos(np.pi/K)
top = [0,0]
for _ in range(150):
    n = rng.integers(2,6); sym = rng.random()<.5; h = np.pi if sym else 2.19; gaps = h*rng.random(n-1)**rng.choice([.1,1,3])
    if sym: gaps = (gaps+gaps[::-1])/2
    lam = np.r_[0,np.cumsum(gaps)]; s = np.sort(rng.random(4)); E = [(s[0],s[1]),(s[2],s[3])]; e = s[1]-s[0]+s[3]-s[2]
    if e < .15 or min(s[1]-s[0],s[3]-s[2]) < .02: continue
    v = max(best(lam,E,x) for x in [0,1,(s[1]+s[2])/2]); q = v/(cn(n,1/e)*(1 if sym else n)); top[int(sym)] = max(top[int(sym)],q)
print('Theorem 1.1: largest quotient %.3f; Theorem 1.2: %.3f'%tuple(top)); assert max(top) < 1
