# Curated by Paata Ivanisvili
# N203 paper audit 2: Lemma 2.1 (transfer). Own test, all means E_x T_I computed exactly by enumeration of the places.
import numpy as np, itertools as it, math
from math import comb
rng=np.random.default_rng(203)
def ET(x,k,q):
    # dictionary: k-set of places in the trace -> mean of the product of the letters there, for the word x
    n=len(x); p=1-q; pmf=lambda m,j: comb(m,j)*p**j*q**(m-j); out={}
    for i in it.combinations(range(1,n+1),k):
        if not all(x[a-1] for a in i): continue
        gaps=[i[0]-1]+[i[r+1]-i[r]-1 for r in range(k-1)]
        for g in it.product(*[range(m+1) for m in gaps]):
            pr=p**k
            for m,j in zip(gaps,g): pr*=pmf(m,j)
            l=[g[0]+1]
            for j in g[1:]: l.append(l[-1]+j+1)
            out[tuple(l)]=out.get(tuple(l),0)+pr
    return out
def F(x,y,k,Z):
    s=0
    for i in it.combinations(range(1,len(x)+1),k):
        c=math.prod(y[a-1] for a in i)-math.prod(x[a-1] for a in i)
        if c: 
            t=Z[0]**i[0]
            for r in range(1,k): t*=Z[r]**(i[r]-i[r-1])
            s+=c*t
    return s
worst_id=0; worst_in=9e9; tight=0; worst27=9e9; cnt=0; side=-9e9
for trial in range(1500):
    n=int(rng.integers(2,8)); k=int(rng.integers(1,min(n,4)+1)); x=tuple(rng.integers(0,2,n)); y=tuple(rng.integers(0,2,n))
    if x==y: continue
    q=float(rng.choice([1e-9,1e-4,.01,.1,.3,.5,.7,.9,.99,.9999])); p=1-q
    ex,ey=ET(x,k,q),ET(y,k,q); D={I:ey.get(I,0)-ex.get(I,0) for I in set(ex)|set(ey)}
    if not D: continue
    eps=max(abs(v) for v in D.values())
    # identity (2.2) at a random point
    u=rng.normal(size=k)+1j*rng.normal(size=k); Z=q+p*u
    G=sum(v*u[0]**(I[0]-1)*np.prod([u[r]**(I[r]-I[r-1]-1) for r in range(1,k)]) for I,v in D.items())
    lhs=np.prod(Z)*G; rhs=p**k*F(x,y,k,Z); worst_id=max(worst_id,abs(lhs-rhs)/(abs(rhs)+p**k*1e-6+1e-300)*1.0 if abs(rhs)>1e-12*p**k else 0)
    # the lemma at points close to 1, close to the circle, or anywhere in the disc
    mode=rng.integers(0,3); 
    if mode==0: a=10**rng.uniform(-6,0,k); ph=a*rng.uniform(-2,2,k); Zs=np.exp(-a+1j*ph)
    elif mode==1: a=10**rng.uniform(-6,-1,k); ph=rng.uniform(-np.pi,np.pi,k); Zs=np.exp(-a+1j*ph)
    else: Zs=np.sqrt(rng.uniform(0,1,k))*np.exp(1j*rng.uniform(-np.pi,np.pi,k))
    f=abs(F(x,y,k,Zs))
    if f==0: continue
    kap=((1+Zs)/(1-Zs)).real.min(); 
    if kap<=0: continue
    A=-math.log(f); W=-np.log1p(-abs(Zs)).sum(); W1=-np.log1p(-abs(Zs)**2).sum(); R=2*q/(p*kap); cnt+=1
    left=-math.log(eps); worst_in=min(worst_in,14*(1+q/(p*kap))*(A+k+W)-left); worst27=min(worst27,(2*R+1)*(A+W1+k*math.log(32))-left); tight=max(tight,left/((2*R+1)*(A+W1+k*math.log(32))))
    # the two sides of the strip
    w=(1+Zs)/(1-Zs); 
    for s in np.concatenate([[0],rng.normal(size=6)*10**rng.uniform(-2,3,6)]):
        for re_,cap in ((-.5,1.),(R,eps)):
            v=re_+1j*s; wv=(1+v)*w.real+1j*w.imag; Zv=(wv-1)/(wv+1); b=math.log(cap)+k*math.log(4)+2*k*math.log(1+abs(v))+W1; fv=abs(F(x,y,k,Zv)); 
            if fv>0: side=max(side,math.log(fv)-b)
print("cases",cnt); print("identity (2.2): largest relative error %.1e"%worst_id); print("smallest margin (right - left) in Lemma 2.1: %.3f"%worst_in)
print("smallest margin in log(1/eps)<=(2R+1)(a+W'+k log 32): %.3f ; largest quotient left/right %.3f"%(worst27,tight)); print("Step 4, both sides of the strip: largest log(|F|/bound) = %.3f (must be <= 0)"%side)
