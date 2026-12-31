# Curated by Paata Ivanisvili
# numerical check: u_T(p)^2 m <= s J^2, E=(p-d,p)\T, m=|E|, s=d-m=|T n (p-d,p)|, J=int_E X_T dx.   prints the largest value of u sqrt(m/s)/J
import sys, time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np
from flux import refine_t,Xint
from one_set_test import profile
def ratio(S,t,P,k,s,z):
    # p in component k at relative position s; window ends in gap number j or in a component: d given by the point p-d=z
    p=S[k][0]+s*(S[k][1]-S[k][0]); x,u=P[k]; up=np.interp(p,x,u); J=0.;m=0.
    gaps=[(S[i][1],S[i+1][0]) for i in range(k)]
    for a,b in gaps:
        if b<=z: continue
        lo=max(a,z); J+=Xint(S,t,a,b,lo,b); m+=b-lo
    if z<S[0][0]:
        # infinite gap: X = prod|x-t|/sqrt prod, substitution
        L=S[0][0]-z; n=4000; v=(np.arange(n)+.5)/n*np.sqrt(L); y=S[0][0]-v*v; f=np.ones(n)
        for i,(l,r) in enumerate(S):
            f=f/np.sqrt(np.abs(y-r))
            if i>0: f=f/np.sqrt(np.abs(y-l))
        f=f*np.abs(np.prod(y[:,None]-t[None,:],axis=1)); J+=(2*f).sum()*np.sqrt(L)/n; m+=L
    d=p-z; return (up*np.sqrt(m/(d-m))/J if m>0 else 0.),m/d
if __name__=='__main__':
    rng=np.random.default_rng(5); t0=time.time(); best=0; cnt=0
    while time.time()-t0<float(sys.argv[1]):
        n=int(rng.integers(1,7)); L=np.exp(rng.uniform(-4,1.5,size=n)); G=np.exp(rng.uniform(-4,1.5,size=n-1)); k=int(rng.integers(0,n)); s=rng.uniform(.02,.98); zz=rng.uniform(0,1.3)
        def f(L,G,s,zz):
            S=[];q=0.
            for i in range(n): S.append((q,q+L[i])); q+=L[i]+(G[i] if i<n-1 else 0)
            t=refine_t(S); P,h=profile(S); p=S[k][0]+s*L[k]; z=p-zz*(p-S[0][0])-1e-9
            if z>=S[k][0]: return 0.
            return ratio(S,t,P,k,s,z)[0]
        c=f(L,G,s,zz); st=.6
        while st>.05:
            L2=L*np.exp(st*rng.normal(size=n)*(rng.random(n)<.6)); G2=G*np.exp(st*rng.normal(size=n-1)*(rng.random(n-1)<.6)); s2=np.clip(s*np.exp(st*rng.normal()*.5),.003,.997); z2=zz*np.exp(st*rng.normal()*.5)
            if (n>1 and G2.min()<1e-4*L2.max()) or L2.min()<1e-4*L2.max(): st*=.95; continue
            w=f(L2,G2,s2,z2)
            if w>c: c,L,G,s,zz=w,L2,G2,s2,z2
            else: st*=.93
        cnt+=1
        if c>best: best=c; print('%.4f'%c,'n=%d k=%d s=%.3f zz=%.3f'%(n,k,s,zz),np.round(L/L.max(),4).tolist(),np.round(G/L.max(),4).tolist(),flush=True)
    print(cnt,'runs; largest u sqrt(m/s)/J = %.4f (claim: <= 1)'%best)
