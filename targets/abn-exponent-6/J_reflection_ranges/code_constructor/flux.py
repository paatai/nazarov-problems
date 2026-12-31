# Curated by Paata Ivanisvili
# numerical check: u_T(p) <= (F(s/w)/pi) int_Z X_T dt, Z=(beta-2w,beta) in the gap to the left of the component containing p=beta+s, F(tau)=arccosh(1+tau)+sqrt(tau(2+tau))
import sys, time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from one_set_test import profile
NG=40; GX,GW=np.polynomial.legendre.leggauss(NG)
def F(t): return np.arccosh(1+t)+np.sqrt(t*(2+t))
def crit(S):
    # critical points t_j of u_T: zeros of the polynomial; u' has zero in each component = argmax of u
    P,h=profile(S); return P,h
def refine_t(S):
    # recompute t by the fixed point used in profile, high precision: use quadrature with theta-substitution on each component
    M=len(S); t=np.array([(l+r)/2 for l,r in S]); n=400; th=(np.arange(n)+.5)/n*np.pi
    X=[(l+r)/2+(r-l)/2*np.cos(th) for l,r in S]
    base=[]
    for i,(l,r) in enumerate(S):
        f=np.ones(n)
        for j,(a,b) in enumerate(S):
            if j!=i: f=f/np.sqrt(np.abs((X[i]-a)*(X[i]-b)))
        base.append(f)
    for it in range(2000):
        t0=t.copy()
        for i in range(M):
            p=base[i].copy()
            for j in range(M):
                if j!=i: p=p*(X[i]-t[j])
            t[i]=(p*X[i]).sum()/p.sum()
        if np.abs(t-t0).max()<1e-15*(S[-1][1]-S[0][0]): break
    return t
def Xint(S,t,a,b,lo,hi):
    # integral of X over (lo,hi) inside the gap (a,b)
    n=4000; c=(a+b)/2; w=(b-a)/2; th0=np.arcsin(np.clip((lo-c)/w,-1,1)); th1=np.arcsin(np.clip((hi-c)/w,-1,1)); th=th0+(np.arange(n)+.5)/n*(th1-th0); x=c+w*np.sin(th); f=np.ones(n)
    for (l,r) in S:
        if abs(r-a)>1e-15: f=f/np.sqrt(np.abs(x-r))
        if abs(l-b)>1e-15: f=f/np.sqrt(np.abs(x-l))
    f=np.abs(f*np.prod(x[:,None]-t[None,:],axis=1)); return f.sum()*(th1-th0)/n
if __name__=='__main__':
    rng=np.random.default_rng(2); t0=time.time(); best=0; cnt=0
    def ratio(S,k,s,z):
        # gap k between comps k,k+1; p in comp k+1 at distance s (fraction), Z fraction z of gap
        P,h=profile(S); a=S[k][1]; b=S[k+1][0]; L=S[k+1][1]-b; x,u=P[k+1]; p=b+s*L; up=np.interp(p,x,u); t=refine_t(S); w=z*(b-a)/2; m=Xint(S,t,a,b,b-2*w,b); return up*np.pi/(F(s*L/w)*m)
    while time.time()-t0<float(sys.argv[1]):
        n=rng.integers(2,6); L=np.exp(rng.uniform(-4,1.5,size=n)); G=np.exp(rng.uniform(-5,1.5,size=n-1)); k=rng.integers(0,n-1); s=rng.uniform(.02,.98); z=rng.choice([1.,rng.uniform(.05,1.)])
        def f(L,G,s,z):
            S=[];p=0.
            for i in range(n): S.append((p,p+L[i])); p+=L[i]+(G[i] if i<n-1 else 0)
            return ratio(S,k,s,z)
        c=f(L,G,s,z); st=.6
        while st>.05:
            L2=L*np.exp(st*rng.normal(size=n)); G2=G*np.exp(st*rng.normal(size=n-1)); s2=np.clip(s*np.exp(st*rng.normal()),.003,.997); z2=min(1.,z*np.exp(st*rng.normal()))
            if G2.min()<1e-4*L2.max() or L2.min()<1e-4*L2.max(): st*=.95; continue
            w=f(L2,G2,s2,z2)
            if w>c: c,L,G,s,z=w,L2,G2,s2,z2
            else: st*=.93
        cnt+=1
        if c>best: best=c; print('%.4f'%c,'n=%d k=%d s=%.3f z=%.3f'%(n,k,s,z),np.round(L/L.max(),4).tolist(),np.round(G/L.max(),4).tolist(),flush=True)
    print(cnt,'runs; largest ratio u(p)/(F/pi int_Z X) = %.4f (Proposition: <= 1)'%best)
    
