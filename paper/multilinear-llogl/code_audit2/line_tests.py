# Curated by Paata Ivanisvili
# Tests of Proposition 3.1 and of Theorem 1 on the line (evidence only; no verdict depends on them).
# R f(x) = (1/Gamma((m+1)/2)) int_0^oo s^{(m-1)/2} k_s(x) h_s(x)^{m-1} ds   (heat representation, any m >= 2),
# h_s, k_s are explicit for step functions.  For m = 2 the values are compared with a closed formula.
import numpy as np, sys
from scipy.special import erf, gamma
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def Rf(x,edges,vals,m,dt=0.12):
    # f = vals[j] on (edges[j],edges[j+1]); x must not be an edge
    d=np.min(np.abs(x[:,None]-edges[None,:]),axis=1).min(); span=np.abs(x[:,None]-edges[None,:]).max()
    tau=np.arange(np.log(1e-5/span**2),np.log(45/d**2)+dt,dt); s=np.exp(tau)
    jump=np.diff(np.concatenate([[0.],vals,[0.]]))          # f = sum jump_i 1_{y>edges_i}
    out=np.zeros(len(x)); r=np.sqrt(s)
    for i0 in range(0,len(x),200):
        u=x[i0:i0+200,None,None]-edges[None,:,None]
        E=np.exp(-np.minimum(s*u**2,700)); H=erf(r*u)
        k=-(jump[None,:,None]*E).sum(1)/(2*s)               # int (x-y) f e^{-s(x-y)^2}
        h=np.sqrt(np.pi)/(2*r)*(jump[None,:,None]*H).sum(1) # int f e^{-s(x-y)^2}
        out[i0:i0+200]=(s**((m+1)/2)*k*np.maximum(h,0)**(m-1)).sum(1)*dt/gamma((m+1)/2)
    return out
def exact2(x,edges,vals):
    L=lambda a,b: np.arcsinh(b/np.abs(a))
    tot=np.zeros(len(x))
    for i,c in enumerate(vals):
        for j,e in enumerate(vals):
            if c*e==0: continue
            a1,a0=x-edges[i],x-edges[i+1]; b1,b0=x-edges[j],x-edges[j+1]
            tot+=c*e*(-(L(a1,b1)-L(a1,b0))+(L(a0,b1)-L(a0,b0)))
    return tot
def grid(edges,lo,hi,per):
    e=np.unique(np.concatenate([[lo,hi],edges[(edges>lo)&(edges<hi)]])); X=[];W=[]
    g,w=np.polynomial.legendre.leggauss(per)
    for a,b in zip(e[:-1],e[1:]):
        # grading towards both ends (logarithmic singularities at the jumps)
        t=(g+1)/2; y=t*t*(3-2*t); X.append(a+(b-a)*y); W.append((b-a)*w/2*6*t*(1-t))
    return np.concatenate(X),np.concatenate(W)
def val(edges,vals,x): 
    i=np.searchsorted(edges,x)-1; return np.where((i>=0)&(i<len(vals)),np.append(vals,0)[np.clip(i,0,len(vals))],0.)
e=np.array([-1.,-.3,.2,.9,4.]); v=np.array([2.,0.,5.,1.]); x=np.array([-3.,-.77,0.05,.4,.95,2.2,7.])
print('check of the representation for m=2: max. relative difference to the closed formula',np.max(np.abs(Rf(x,e,v,2)/exact2(x,e,v)-1)))
def quant(edges,vals,m,delta):            # delta-quantile of (f^m+|Rf|)/<f>_J^m on J=(-1,1)
    x,w=grid(edges,-1,1,10); f=val(edges,vals,x); a=(f*w).sum()/2
    if a<=1e-9: return np.inf
    q=(f**m+np.abs(Rf(x,edges,vals,m)))/a**m; o=np.argsort(q); c=np.cumsum(w[o]); return q[o][np.searchsorted(c,2*delta)]
def ratio(edges,vals,m):                  # Theorem 1 for I=(-1,1), WITHOUT the assumption that f vanishes outside I
    x,w=grid(edges,-1,1,10); f=val(edges,vals,x); a=(f*w).sum()/2
    if a<=1e-9: return 0
    return (w*f*np.log(np.e+f/a)).sum()/((w*np.abs(Rf(x,edges,vals,m))**(1/m)).sum()+(w*f).sum())
def rand(inside):
    n=rng.integers(2,9); ed=np.sort(rng.uniform(-1,1,n))
    if not inside:
        k=rng.integers(1,4); ed=np.sort(np.concatenate([ed,np.sign(rng.normal(size=k))*(1+np.exp(rng.uniform(-3,3,k)))]))
    ed=np.unique(np.round(ed,7)); v=np.exp(rng.normal(0,2.5,len(ed)-1))*(rng.random(len(ed)-1)<.6); return ed,v
def climb(obj,better,inside,rounds,steps):
    best=None
    for _ in range(rounds):
        ed,v=rand(inside); b=obj(ed,v)
        for _ in range(steps):
            ed2,v2=ed.copy(),v.copy(); i=rng.integers(len(v2)); r=rng.random()
            if r<.5: v2[i]=v2[i]*np.exp(rng.normal(0,.7)) if v2[i]>0 else (np.exp(rng.normal(0,2)) if rng.random()<.3 else 0)
            elif r<.6: v2[i]=0
            else:
                j=rng.integers(len(ed2)); ed2[j]+=rng.normal(0,.1)*10**rng.uniform(-3,0)*(1+abs(ed2[j])); 
                if inside: ed2=np.clip(ed2,-1,1)
                if np.any(np.diff(ed2)<1e-6): continue
            c=obj(ed2,v2)
            if better(c,b): ed,v,b=ed2,v2,c
        if best is None or better(b,best[0]): best=(b,ed,v)
    return best
for m in (2,3,5):
    for delta in (.5,.2,.05):
        b=climb(lambda e,v:quant(e,v,m,delta),lambda a,b:a<b,False,6,150); print('m=%d delta=%.2f: smallest delta-quantile found %.4g (its 1/m-th power %.3g)'%(m,delta,b[0],b[0]**(1/m)))
    for ins in (True,False):
        b=climb(lambda e,v:ratio(e,v,m),lambda a,b:a>b,ins,6,150); print('m=%d Theorem 1, support inside I: %s: largest ratio found %.3f'%(m,ins,b[0]))
