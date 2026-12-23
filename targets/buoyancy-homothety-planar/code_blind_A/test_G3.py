"""Evidence only.  Polygons with centroid 0 (symmetric or not); V, V0 = cone measures of K, polar(K).
   M(x,n)=<x,n>.  Compare E_{VxV0} F(M) with the disc, and E_{V0}[h_B/h_K], E_V[h_B/h_K] with Lambda(D)."""
import numpy as np
from test_G import hull, area, capdata
from scipy.optimize import brentq
rng=np.random.default_rng(5)
def Lam(D):
    th=brentq(lambda t:t-np.sin(t)*np.cos(t)-np.pi*D,1e-6,np.pi-1e-6); return 2*np.sin(th)**3/(3*np.pi*D)
def centroid(P):
    Q=np.roll(P,-1,0); c=P[:,0]*Q[:,1]-P[:,1]*Q[:,0]; return ((P+Q)*c[:,None]).sum(0)/(3*c.sum())
def F(M,r):
    return np.where(M>r,(M-r)**2*(2*M+r)/np.maximum(M,1e-300)**2/6,0.0)
def sampleV(P,n):
    Q=np.roll(P,-1,0); c=P[:,0]*Q[:,1]-P[:,1]*Q[:,0]; xs=[];ws=[]
    for i in range(len(P)):
        s=(np.arange(n)+.5)/n; xs.append(P[i]+(Q[i]-P[i])*s[:,None]); ws.append(np.full(n,c[i]/n))
    w=np.concatenate(ws); return np.vstack(xs),w/w.sum()
def polar(P):
    Q=np.roll(P,-1,0); N=np.c_[Q[:,1]-P[:,1],P[:,0]-Q[:,0]]; h=(N*P).sum(1); return N/h[:,None]
rs=(0.0,0.3,0.6,0.85)
th=(np.arange(200000)+.5)*2*np.pi/200000
disc=[F(np.cos(th),r).mean() for r in rs]
for trial in range(14):
    sym=trial%2==0
    while True:
        m=rng.integers(3,7); X=rng.normal(size=(m,2)); X/=np.hypot(X[:,0],X[:,1])[:,None]**rng.uniform(0,1.1)
        P=hull(np.vstack([X,-X]) if sym else X)
        if len(P)>=3:
            P=P-centroid(P)
            if ((np.roll(P,-1,0)[:,1]-P[:,1])*P[:,0]+(P[:,0]-np.roll(P,-1,0)[:,0])*P[:,1]).min()>1e-3: break
    x,w=sampleV(P,120); n,wn=sampleV(polar(P),120); M=x@n.T
    e2=w@(M**2)@wn; vals=[w@F(M,r)@wn for r in rs]
    out="sym" if sym else "gen"
    s="%s n=%d E M=%.1e E M^2=%.4f(<=.5) ratios "%(out,len(P),w@M@wn,e2)+" ".join("%.4f"%(v/d) for v,d in zip(vals,disc))
    K=area(P); hmm=[]
    for D in (0.05,0.2,0.5,0.8):
        hr=np.array([capdata(P,ni/np.hypot(*ni),D*K)[2]/(D*K)/((P@ni).max()/np.hypot(*ni)) for ni in n[::6]]); ww=wn[::6]/wn[::6].sum()
        Q=np.roll(P,-1,0);E=Q-P;L=np.hypot(E[:,0],E[:,1]);nor=np.c_[E[:,1],-E[:,0]]/L[:,None]
        ev=sum(0.5*capdata(P,nor[i],D*K)[2]/(D*K)*L[i] for i in range(len(P)))/K
        l=Lam(D); hmm.append("%.3f/%.3f"%((hr@ww)/l,ev/l))
    print(s,"| E_V0,E_V over Lambda:"," ".join(hmm))
