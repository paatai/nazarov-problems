# Curated by Paata Ivanisvili
# alpha=1, f=W_[n](1+eps g): M=-n s+eps k_g(s)+O(eps^2), k_g(s)=max_{u>=0,|u|=1} E g (P_s u)(P_{-s} u).
# test (a) convexity of k_g, (b) midpoint inequality 2k(s)<=max g+k(2s). exact by enumeration of supports
import numpy as np, itertools, sys
from scipy.optimize import minimize
n=int(sys.argv[1]); K=2**n; rng=np.random.default_rng(int(sys.argv[2]))
W=np.array([[(-1)**bin(i&k).count('1') for k in range(K)] for i in range(K)])/np.sqrt(K); lev=np.array([bin(k).count('1') for k in range(K)])
subs=[list(S) for r in range(1,K+1) for S in itertools.combinations(range(K),r)]
def k(g,s):
    A=(W*np.exp(-s*lev)) @ W.T @ np.diag(g) @ (W*np.exp(s*lev)) @ W.T; A=(A+A.T)/2; best=-1e9
    # KKT screening: use all supports
    for S in subs:
        w,V=np.linalg.eigh(A[np.ix_(S,S)])
        if w[-1]<=best: continue
        for j in range(len(S)-1,-1,-1):
            if w[j]<=best: break
            v=V[:,j]; v=v if v.sum()>0 else -v
            if v.min()>=-1e-12: best=w[j]; break
    return best
def mid(x):
    g=x[:K]; s=abs(x[K])+1e-3
    if s>2.5: return 1
    d=np.ptp(g); 
    if d<1e-9: return 1
    return (g.max()+k(g,2*s)-2*k(g,s))/d
def conv(x):
    g=x[:K]; s=abs(x[K])+0.05; h=0.3*s
    if s>2.5: return 1
    return (k(g,s-h)+k(g,s+h)-2*k(g,s))/np.ptp(g)/h**2
import time; t0=time.time(); bm=bc=1e9; T=float(sys.argv[3]); r=0
while time.time()-t0<T:
    x=np.append(rng.normal(size=K),rng.uniform(0.05,1.5)); r+=1
    for F,name in ((mid,'mid'),(conv,'conv')):
        o=minimize(F,x,method='Nelder-Mead',options=dict(maxiter=250 if n==2 else 60,fatol=1e-9,xatol=1e-7))
        if name=='mid' and o.fun<bm: bm=o.fun; xm=o.x
        if name=='conv' and o.fun<bc: bc=o.fun; xc=o.x
print("n=%d runs=%d  min midpoint quotient %.4e at %s ; min convexity quotient %.4e at %s"%(n,r,bm,np.round(xm,4),bc,np.round(xc,4)))
