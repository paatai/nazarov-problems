# Curated by Paata Ivanisvili.
# Audit 1, Section 6: tests of the construction in Proposition 6.2 and of the constant in Lemma 6.3 (evidence only)
import numpy as np
from math import sqrt,pi,lgamma,log,e
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def Aext(s,a):
    s=np.asarray(s);a=np.asarray(a)
    return lambda x: np.min(a[None,:]+np.abs(np.atleast_1d(x)[:,None]-s[None,:]),axis=1)
def blocks(n):
    out=[];r=n
    while r>0: k=int(rng.integers(1,r+1)); out.append(k); r-=k
    return out
viol=0; mx=0; mg=9; cnt=0
for trial in range(40000):
    n=int(rng.integers(2,13)); B=blocks(n) if rng.random()<.6 else [n]
    # P nondecreasing in blocks (with ties sometimes), |P-Prev|<=2
    P=[];Y=[]
    for k in B:
        p=np.sort(rng.normal(size=k)*rng.exponential()+rng.normal()*rng.choice([0,1,3]))
        if rng.random()<.3: p=np.round(p,0)
        P.append(p); Y.append(np.sort(rng.normal(size=k)*rng.exponential()+rng.normal()*rng.choice([0,.5,2])))
    d=sqrt(sum(((p-p[::-1])**2).sum() for p in P))
    c=2/d*rng.choice([1,rng.random()]) if d>0 else 1.0
    P=[p*min(c,50) for p in P]
    y=np.concatenate(Y); a=np.linalg.norm(np.maximum(y,0)); b=np.linalg.norm(np.minimum(y,0))
    # scale y to the boundary of M_n: t^2 a^2+(t b+sqrt2)^2=4
    q=a*a+b*b; t=(-sqrt(2)*b+sqrt(2*b*b+2*q))/q; Y=[t*v for v in Y]
    S=0; okk=True; g0=0; g1=0
    for p,v in zip(P,Y):
        nu=len(p); l=nu//2; J=list(range(1,l+1)) if nu%2==0 else list(range(0,l+1))
        up=lambda j: nu-l+j-1; lo=lambda j: l+1-j-1
        aj=np.array([(p[up(j)]+p[lo(j)])/2 for j in J]); sj=np.array([(p[up(j)]-p[lo(j)])/2 for j in J])
        al=np.array([(v[up(j)]+v[lo(j)])/2 for j in J]); si=np.array([(v[up(j)]-v[lo(j)])/2 for j in J])
        A=Aext(sj,aj); assert np.allclose(A(sj),aj,atol=1e-9)
        Q=np.zeros(nu); Aa=A(al)
        for i,j in enumerate(J): Q[up(j)]=-Aa[i]+si[i]; Q[lo(j)]=-Aa[i]-si[i]
        if nu>1:
            dq=np.diff(Q); dv=np.diff(v); okk&=(dq>-1e-12).all(); g1+=np.log(np.maximum(dq,1e-300)).sum(); g0+=np.log(np.maximum(dv,1e-300)).sum()
        S+=((p+Q)**2).sum()
    cnt+=1; mx=max(mx,sqrt(S)); mg=min(mg,g1-g0)
    if S>4+1e-9 or not okk or g1<g0-1e-7: viol+=1
print("Prop. 6.2: %d cases, violations %d, max |P+Q| = %.6f, min log-gain of the gaps %.2e"%(cnt,viol,mx,mg))
# constant e^n in Lemma 6.3 for one block: ball sqrt2 B^n and M_n
def phi_ball(n):  # max sum log gaps on |x|=1: solve by Newton on the concave problem max E(x)-(n-1)/2|x|^2 -> |x|=1
    x=np.linspace(-1,1,n)*sqrt(3/n)
    for it in range(200):
        d=np.diff(x); g=np.zeros(n); g[1:]+=1/d; g[:-1]-=1/d; g-=(n-1)*x
        H=np.zeros((n,n)); w=1/d**2
        for i in range(n-1): H[i,i]-=w[i];H[i+1,i+1]-=w[i];H[i,i+1]+=w[i];H[i+1,i]+=w[i]
        H-=(n-1)*np.eye(n); s=-np.linalg.solve(H,g); t=1.0
        while (np.diff(x+t*s)<=0).any(): t/=2
        x=x+t*s
        if np.abs(s).max()<1e-13: break
    return np.log(np.diff(x)).sum(),x
for n in (5,20,100,400,1200):
    L,x=phi_ball(n); lk=n/2*log(pi)-lgamma(n/2+1)
    print("ball n=%4d  (|B|/(e^n n! Phi))^(1/n) = %.4f ; |x|=%.6f; largest gap*sqrt(n)=%.3f (bound 4)"%(n,np.exp((lk-n-lgamma(n+1)-L)/n),np.linalg.norm(x),np.diff(x).max()*sqrt(n)))
