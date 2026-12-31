# Curated by Paata Ivanisvili
# [MC], Corollary 3 against true exponents: A_y(S,T) <= (1/2)|K_i| zeta_d(T) |T| on K_i. |T|=1.
import sys, os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','abn-exponent-4','P_point_reflection','code_audit_PR'))
import numpy as np, time
from scipy.integrate import quad
from scipy.optimize import brentq
from expo2 import pointwise
from ucheck import uvals
def mu(d,c):
    if c>1e8: return 1.
    al=2/np.pi*np.arccos(1/c)
    if d>=1: return 1/al
    m=.5*(1-d); wc=m*c/np.sqrt(c*c-1); rho=lambda w: 2/np.pi*np.arccos(min(1.,w/np.sqrt(w*w-m*m)/c))
    if d<=0: return 2*wc
    F=lambda w1: 2*quad(rho,wc,w1,limit=200)[0]-d
    hi=wc+d/al+1
    while F(hi)<0: hi*=2
    return 2*brentq(F,wc,hi,xtol=1e-10)
def zeta(h1,M,g,X,d):
    D=h1-M; s=g+M; V=np.sqrt((X+h1)/(X+M)); a=(np.arange(200)+.5)/200*s
    m=np.array([mu(d,1+2*(x+X-g)/D) if D>1e-12 else 1. for x in a])
    E=lambda y: min(np.minimum(y,m).mean()*s,V*s); f=lambda y: E(y)-g*y
    hi=V*s/g+1; return brentq(f,.5,hi) if f(.5)>0 else .5
def defect(T): return 1-2*max(uvals(T,[a+(b-a)*f for a,b in T for f in np.linspace(.05,.95,19)]))/sum(b-a for a,b in T)
def ivs(L,G):
    x=0;o=[]
    for i,l in enumerate(L): o.append((x,x+l)); x+=l+(G[i] if i<len(G) else 0)
    c=(o[0][0]+o[-1][1])/2; return [(float(a-c),float(b-c)) for a,b in o]
if __name__=="__main__":
    t0=time.time(); rng=np.random.default_rng(int(sys.argv[1])); lim=float(sys.argv[2]); worst=[];n=0
    while time.time()-t0<lim:
        # S: clusters K_1, K_2 (1 or 2 components each)
        h2=rng.choice([.1,.2,.4,.7,1.]); g=rng.choice([.05,.1,.3,.8]); in1=rng.random()<.35; in2=rng.random()<.2 and h2>=.4
        L=[];G=[]
        if in1: q=.02+.1*rng.random(); f=.3+.4*rng.random(); L+=[f*(1-q),(1-f)*(1-q)]; G+=[q]
        else: L+=[1.]
        G+=[g]
        if in2: q=.1*h2; L+=[.5*(h2-q),.5*(h2-q)]; G+=[q]
        else: L+=[h2]
        S=ivs(L,G); k1=2 if in1 else 1; K=[S[:k1],S[k1:]]
        kT=rng.integers(1,4); LT=rng.dirichlet(np.ones(kT)*2); GT=10**rng.uniform(-1.7,.3,size=kT-1)
        if min(LT)<.05: continue
        T=ivs(LT,GT); d=defect(T) if kT>1 else 0.; z=zeta(1.,h2,g,g,d); z0=np.sqrt((1+1/g)*(1+h2/g))
        pts=[a+(b-a)*f for a,b in S for f in (.213,.4871,.7713)]; hull=T[-1][1]-T[0][0]; um=max(uvals(S,pts))
        ts=(12,15,18,21,24); v=np.array([pointwise(S,[],T,float(t),pts,Amax=1.15*um+.05)[0] for t in ts]); A=np.array([np.polyfit(2*np.pi*np.array(ts,float),v[:,i],1)[0] for i in range(len(pts))]); n+=1
        for i,k in enumerate(K):
            m=sum(b-a for a,b in k); ay=max(A[j] for j,x in enumerate(pts) if k[0][0]<=x<=k[-1][1]); worst.append((ay/(.5*m*z),ay/(.5*m*z0),i+1,round(h2,2),g,kT,round(d,3),round(z,3),round(z0,3)))
    worst.sort(key=lambda w:-w[0]); print(n,'pairs; largest A/(zeta-bound):'); [print('  ratio %.3f (with ((1+h1/g)(1+h2/g))^.5: %.3f) K_%d h2=%.2f g=%.2f #T=%d d(T)=%.3f zeta=%.3f zeta0=%.3f'%w) for w in worst[:6]]
