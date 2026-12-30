# Curated by Paata Ivanisvili
# Test of the exact constants (O1) by linear programmes; period d = 1.
# T = real span of cos((k-N/2)2 pi t), sin((k-N/2)2 pi t); maximize q(t0) subject to |q| <= 1 on E.
# Bound: T_N(B), B = sin(pi(L-b/2))/sin(pi b/2) if L<=1, b>=2L-1;  1/sin(pi b/2) if L<=1, b<=2L-1;
#        1/sin(pi x/2), x = max(b/K, 1-(L-b)/(K-1)), K = ceil(L), if L>1.
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(11)
def basis(N,t):
    f=np.array([k-N/2 for k in range(N+1)]); p=f[f>0]; t=np.asarray(t)[:,None]
    c=[np.cos(2*np.pi*p*t),np.sin(2*np.pi*p*t)]
    if N%2==0: c.append(np.ones(t.shape))
    return np.concatenate(c,axis=1)
def B(L,b):
    if L<=1: return np.sin(np.pi*(L-b/2))/np.sin(np.pi*b/2) if b>=2*L-1 else 1/np.sin(np.pi*b/2)
    K=int(np.ceil(L-1e-12)); x=max(b/K,1-(L-b)/(K-1)); return 1/np.sin(np.pi*x/2)
T=lambda N,y: np.cosh(N*np.arccosh(max(y,1)))
def top(N,iv,t0,m=60):
    s=np.concatenate([(a+c)/2-(c-a)/2*np.cos(np.pi*np.arange(m+1)/m) for a,c in iv]); A=basis(N,s)
    r=linprog(-basis(N,np.array([t0]))[0],A_ub=np.vstack([A,-A]),b_ub=np.ones(2*len(s)),bounds=[(None,None)]*A.shape[1],method="highs")
    return -r.fun if r.status==0 else np.nan
def rset(L):
    n=rng.integers(1,6); e=np.sort(rng.random(2*n))*L
    if rng.random()<.5: e[0]=0
    if rng.random()<.5: e[-1]=L
    return [(e[2*i],e[2*i+1]) for i in range(n) if e[2*i+1]-e[2*i]>.004]
for lo,hi,name in ((.05,.5,"L<=1/2"),(.5,1,"1/2<L<=1"),(1.0001,3.3,"L>1")):
    q=0; cnt=0; qr=0
    for it in range(1500):
        N=int(rng.integers(1,6)); L=rng.uniform(lo,hi); iv=rset(L); b=sum(c-a for a,c in iv)
        if b<.1*min(L,1): continue
        t0=rng.choice([0,L,rng.random()*L]); v=top(N,iv,t0)
        if not np.isfinite(v): continue
        if v>.98*T(N,B(L,b)): v=top(N,iv,t0,1500)          # finer grid for the constraint
        cnt+=1; q=max(q,v/T(N,B(L,b))); qr=max(qr,T(N,B(L,b))/T(N,2*L/b-1))
    print("%-9s %4d sets, largest quotient (value)/T_N(B) = %.5f; largest T_N(B)/T_N(2L/b-1) = %.5f"%(name,cnt,q,qr))
print("one interval [0,b], value at the right end or at the opposite point, divided by T_N(B):")
for N,L,b in ((2,.4,.2),(3,.7,.5),(4,.9,.85),(5,.8,.3)): 
    t0=L if b>=2*L-1 else b/2+.5
    print("   N=%d L=%.2f b=%.2f: %.6f"%(N,L,b,top(N,[(0,b)],t0,1500)/T(N,B(L,b))))
print("L>1, extremal sets (all points of I whose residue lies in an arc):")
for N,L,b in ((2,1.4,.5),(3,1.4,1.2),(3,2.3,1.0),(2,2.7,2.5)):
    K=int(np.ceil(L)); l=L-(K-1); x=max(b/K,1-(L-b)/(K-1)); iv=[]
    for j in range(K):
        a,c=j,min(j+x,L)
        if c>a: iv.append((a,c))
    m=sum(c-a for a,c in iv); t0=(x/2+.5); print("   N=%d L=%.2f b=%.2f: measure %.6f, quotient %.6f"%(N,L,b,m,top(N,iv,t0,1500)/T(N,B(L,b))))
