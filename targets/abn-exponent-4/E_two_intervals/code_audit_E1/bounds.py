# Curated by Paata Ivanisvili
# exact n, H_N against the explicit bounds of Lemma 12; (9.4), Lemma 10, (9.10) for random sets with exact heights
import numpy as np, time
from heights import martin
from scipy.optimize import brentq
rng=np.random.default_rng(5); t0=time.time()
a=lambda D: 2*np.sqrt(D*(1+D))/(1+2*D)
def nplus_i(q,k):
    p=q; c=1-q; r=k; g=np.arccos(1/(1+2*r)); b=g/2; G=np.pi/2-g
    psi=brentq(lambda s: np.sin(s)*np.sin(s+g)/np.cos(g)-p,0,G); th=psi+g
    mh=np.cos(th)/(2*np.cos(g)); nh=np.sin(psi)/(2*np.cos(g))
    X=np.sqrt(((r+c/2)/np.sqrt(r*(r+c))-1)*(2/p)*(nh-p/2)); Z=np.sqrt(((r+p/2)/np.sqrt(r*(r+p))-1)*(2/c)*(mh-c/2))
    if X*Z>=1: return np.inf
    return q/2*(1+(1+Z)/(1-X*Z)*(1-np.sin(th))/np.sin(th))
def nplus_ii(q,k):
    B=1+k; tau=q/k; y=q*np.linspace(1e-4,1-1e-9,20001); A=np.log((1+1/tau)*(1+k/(1-q)))/8; b=np.log((q/y)*(B-y)/(B-q))/4
    s=np.tanh(A); w=np.tanh(A+b); P=np.log((1+np.sqrt(1-s*s))/(w+np.sqrt(np.maximum(w*w-s*s,0))))/np.log((1+np.sqrt(1-s*s))/s)
    return (np.sqrt(y*(B-y))-np.sqrt(q*(B-q))*P).max()
def HN(q,k):
    x=np.linspace(-1.5,np.pi/2-1e-9,60001); rho=np.sqrt((q+k)/(1+k)); return (((1-np.cos(x))/2+q*np.cos(x)/2)/((2/np.pi)*np.arctan(rho*np.tan(np.pi/4+x/2)))).min()
R1=[];R2=[];R3=[];best=[]
for _ in range(400):
    k=10**rng.uniform(-5,np.log10(.25)); q=min(.5,k*10**rng.uniform(-2.5,5)); n=martin([(0,q),(q+k,1+k)],500)[1][0]
    i,ii=nplus_i(q,k),nplus_ii(q,k); R1.append(i/n); R2.append(ii/n); best.append(min(i,ii)/n)
    if q<=.06: om=(2/np.pi)*np.arctan(np.sqrt((q+k)/(1+k))); R3.append(HN(q,k)/(q/(2*om)*(1-1.022*q/(1-q))))
print('Lemma 12: min n+(i)/n %.5f, min n+(ii)/n %.5f, max of min(i,ii)/n %.4f; min HN/H- %.5f (all minima must be >= 1)'%(min(R1),min(R2),max(best),min(R3)))
c4=[];c10=[];c11=[];nd=0
at=lambda x: a(max(min(x,3)-.02,0)); L=lambda d: 1-2.6*d-20*d*d
for _ in range(12000):
    J=rng.integers(2,8); l=10**rng.uniform(-4,0,J)
    if rng.random()<.6: l[rng.integers(J)]=l.sum()*10**rng.uniform(0,2)
    l/=l.sum(); g=10**rng.uniform(-3,.7,J-1); p=0;S=[]
    for i in range(J): S.append((p,p+l[i])); p+=l[i]+(g[i] if i<J-1 else 0)
    try: h=martin(S,160)[1]
    except np.linalg.LinAlgError: continue
    if h.max()>.5001: continue
    cg=np.concatenate([[0],np.cumsum(g)])
    for i in range(J):
        l_=[(cg[i]-cg[j],h[j]) for j in range(i) if cg[i]-cg[j]>=.1]; r_=[(cg[j]-cg[i],h[j]) for j in range(i+1,J) if cg[j]-cg[i]>=.1]
        s=max([a(D)*u for D,u in l_] or [0])+max([a(D)*u for D,u in r_] or [0])
        if s>0: c4.append((.5-h[i])/s)
    i=h.argmax(); d=1-2*h[i]
    if d<1e-7: continue
    for j in range(J):
        if j!=i: c10.append(d/(8*min(abs(cg[j]-cg[i]),.1)*h[j]**2))
    if d<=1/21:
        nd+=1; lev=np.sort(np.delete(h,i))
        def rr(lam):
            R=max([cg[j]-cg[i] for j in range(i+1,J) if h[j]>=lam] or [0]); Le=max([cg[i]-cg[j] for j in range(i) if h[j]>=lam] or [0]); return R,Le
        for x in lev:
            for y in lev:
                if y<x:
                    (r1,l1),(r2,l2)=rr(x),rr(y); s=2*L(d)*(x*at(r1-.1)+y*at(r2-r1-.1)+x*at(l1-.1)+y*at(l2-l1-.1))
                    if s>0: c11.append(d/s)
print('sets with d<=1/21: %d;  min quotient (9.4) %.4f [%d], Lemma 10 %.3f [%d], (9.10) %.4f [%d] (must be >= 1 up to 1e-3 of the quadrature)'%(nd,min(c4),len(c4),min(c10),len(c10),min(c11),len(c11)))
print('time %.0f s'%(time.time()-t0))
