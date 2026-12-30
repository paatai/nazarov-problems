# Curated by Paata Ivanisvili
# RESULT: the inequality is FALSE (n = 2, p = sin(pi t), E at both ends of I; constructor_A2.md, Section 5); random searches with this script did not find it.
# F_E(p) = log sup_I|p| - int_E log|p| dmu_E,  mu_E = arcsine law in the measure coordinate of E, I=[0,1], |E|=delta.
# Question: F_E(p) <= N log(4/delta) for all p in H_Lambda, |Lambda|=N+1, all E?   (true for polynomials)
# For given p the worst E is computed exactly on a grid by dynamic programming (C kernel, compiled to /tmp).
import sys, os, ctypes, subprocess, numpy as np
from scipy.optimize import minimize
SRC = r'''
#include <stdlib.h>
#include <math.h>
double worst(const double*L,const double*w,int G,int m,int*pick){
  double*prev=malloc(sizeof(double)*(G+1)),*D=malloc(sizeof(double)*G);
  int*par=NULL; if(pick) par=malloc(sizeof(int)*(size_t)G*m);
  for(int j=0;j<=G;j++)prev[j]=0;
  for(int i=0;i<m;i++){ double best=INFINITY; int bj=-1;
    for(int j=0;j<G;j++) D[j]=(j<i)?INFINITY:(w[i]*L[j]+prev[j]);
    prev[0]=INFINITY;
    for(int j=0;j<G;j++){ if(D[j]<best){best=D[j];bj=j;} if(par)par[(size_t)i*G+j]=bj; prev[j+1]=best; } }
  double r=prev[G];
  if(pick){int j=G-1;for(int i=m-1;i>=0;i--){int b=par[(size_t)i*G+j];pick[i]=b;j=b-1;if(j<0)j=0;}free(par);}
  free(prev);free(D);return r;}
'''
os.makedirs('/tmp/ck', exist_ok=True)
so = '/tmp/ck/dp_%d.so' % os.getpid()
open(so + '.c', 'w').write(SRC); subprocess.check_call(['gcc', '-O2', '-shared', '-fPIC', '-o', so, so + '.c', '-lm'])
lib = ctypes.CDLL(so); lib.worst.restype = ctypes.c_double

def dp(L, w, want=False):
    L = np.ascontiguousarray(L, dtype=float); m = len(w)
    pk = (ctypes.c_int * m)() if want else None
    r = lib.worst(L.ctypes.data_as(ctypes.c_void_p), w.ctypes.data_as(ctypes.c_void_p), len(L), m, pk)
    return (r, np.array(pk)) if want else r

def weights(m):
    F = (2 / np.pi) * np.arcsin(np.sqrt(np.arange(m + 1) / m))
    return np.ascontiguousarray(np.diff(F))

def build(x, N):
    lam = np.concatenate([[0.0], np.cumsum(np.abs(x[:N]) + 1e-2)])
    lam = lam - lam.mean()
    z = x[N:2 * N] + 1j * x[2 * N:3 * N]
    M = np.exp(1j * np.outer(z, lam)); M = M / np.abs(M).max(axis=1, keepdims=True)
    return lam, np.linalg.svd(M)[2][-1].conj()

class Prob:
    def __init__(s, N, delta, G):
        s.N, s.G = N, G; s.m = max(2, int(round(delta * G))); s.w = weights(s.m)
        s.target = N * np.log(4 * G / s.m)
        K = 4; sub = (np.arange(K) + 0.5) / K / G; s.K = K
        s.tt = (np.arange(G)[:, None] / G + sub[None, :]).ravel(); s.eps = 0.35 / K / G
        s.tend = np.concatenate([np.arange(G + 1) / G])
    def logp(s, lam, c):
        e = np.exp(1j * np.outer(s.tt, lam)); d = np.exp(-s.eps * lam)
        a = np.abs(e @ (c * d)); b = np.abs(e @ (c / d)); fl = max(a.max(), b.max()) * (s.eps / 4) ** s.N   # floor: a zero of order N at distance eps/4
        L = 0.5 * (np.log(np.maximum(a, fl)) + np.log(np.maximum(b, fl)))
        return L.reshape(s.G, s.K).mean(axis=1)
    def F(s, lam, c, want=False):
        M = np.log(np.abs(np.exp(1j * np.outer(s.tend, lam)) @ c)).max()
        r = dp(s.logp(lam, c), s.w, want)
        if want: return (M - r[0] - s.target) / s.N, r[1]
        return (M - r - s.target) / s.N

if __name__ == '__main__':
    N = int(sys.argv[1]); delta = float(sys.argv[2]); trials = int(sys.argv[3]); seed = int(sys.argv[4]); G = int(sys.argv[5])
    rng = np.random.default_rng(seed); P = Prob(N, delta, G)
    def f(x):
        try: return -P.F(*build(x, N))
        except Exception: return 1.0
    res = []
    for tr in range(trials):
        sc = rng.choice([0.5, 2, 6.3, 12.6, 20]); kind = rng.integers(3)
        steps = rng.uniform(0, 1, size=N) * sc if kind == 0 else (np.full(N, sc) if kind == 1 else np.where(rng.uniform(size=N) < 0.5, 0.0, sc))
        zz = rng.uniform(0, 1, size=N) if rng.uniform() < 0.5 else np.full(N, rng.uniform(0, 1)) + 0.02 * rng.normal(size=N)
        x = np.concatenate([steps, zz, rng.normal(size=N) * rng.choice([0, 0.02, 0.2])])
        r = minimize(f, x, method='Nelder-Mead', options=dict(maxiter=150 * N, xatol=1e-4, fatol=1e-5))
        res.append((-r.fun, r.x))
    res.sort(key=lambda a: -a[0])
    print('N', N, 'delta', round(P.m / G, 4), 'best (F-N log(4/delta))/N:', [float(round(r[0], 4)) for r in res[:6]])
    for r in res[:3]:
        lam, c = build(r[1], N)
        print('   ', round(r[0], 4), 'lam', np.round(lam, 2), 'z', np.round(r[1][N:2 * N] + 1j * r[1][2 * N:], 3))
    sys.stdout.flush()
