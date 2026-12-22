# Independent tests of Section 5 (Lemma 3, Lemma 4, the function F and the four cases); floating point, attack only.
import math
import numpy as np
rng=np.random.default_rng(5)
gx,gw=np.polynomial.legendre.leggauss(24); gx=(gx+1)/2; gw=gw/2

def grid(br):
    br=np.unique(np.concatenate([[0,1],np.clip(br,0,1)])); a=br[:-1]; h=np.diff(br)
    return (a[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
class M:
    def __init__(s,p,lam,br):
        s.t,w=grid(br); r=w*((1-lam)*(1-s.t)+lam*s.t)**p; s.w=r/r.sum()
    def E(s,f): return float((s.w*f).sum())
    def V(s,f): return s.E(f*f)-s.E(f)**2
    def C(s,f,g): return s.E(f*g)-s.E(f)*s.E(g)
def D(p):
    best=0
    for lam in np.linspace(0,1,4001):
        m=M(p,lam,[]); e=m.E(m.t); best=max(best,m.V(m.t)/e)
    return best
DD={p:D(p) for p in (0,1,2,3,6,20,60)}
print('D_{p+2}:',{p+2:round(v,7) for p,v in DD.items()})

if __name__=="__main__":
    def cbr(k):
        a=rng.random(k)*2; b=rng.random(k)*2
        x=[]
        for i in range(k):
            for j in range(i):
                den=(a[i]-a[j])-(b[i]-b[j])
                if abs(den)>1e-12: x.append((a[i]-a[j])/den)
        return a,b,np.array(x)
    # Lemma 3 (a),(b),(c) and Lemma 4 for random data
    w3=[-9,-9,-9,-9]
    for it in range(30000):
        p=int(rng.choice(list(DD))); lam=rng.choice([0,1,rng.random(),rng.random()**4]); Dp=DD[p]
        a,b,x=cbr(rng.integers(1,5)); a2,b2,x2=cbr(rng.integers(1,5)); m=M(p,lam,np.concatenate([x,x2])); t=m.t
        f=lambda a,b:np.min(a[:,None]*(1-t)+b[:,None]*t,axis=0)
        h=f(a,b); h=h/max(1.0,h.max())*rng.choice([1,rng.random()]); w3[0]=max(w3[0],m.V(h)-m.E(h)/3)
        e=m.E(t); w3[1]=max(w3[1],m.V(t)-e*(1-e)/2)
        A=rng.random()*(1-t)+rng.random()*t if rng.random()<.5 else (t if rng.random()<.5 else 1-t); w3[2]=max(w3[2],m.C(h,A)-Dp*m.E(h))
        h2=h; g=f(a2,b2); g=1-g/max(1.0,g.max())      # convex in [0,1]
        c=min(1.0,max(0.0,np.min(np.where(g>1e-15,h2/np.maximum(g,1e-15),9)))); h1=c*g
        L=h2-h1; mm=(h1+h2)/2
        if m.E(L)>1e-9: w3[3]=max(w3[3],m.C(L,mm)/m.E(L)-Dp, (-m.C(L,mm)/m.E(L)-Dp))
    print('Lemma 3: max(Var h-Eh/3)=%.2e, max(V-e(1-e)/2)=%.2e, max(Cov(u,A)-D E u)=%.2e;  Lemma 4: max(|Cov(L,m)|/E L-D)=%.2e'%tuple(w3),flush=True)
    # the function F and (5.2)
    def parts(p,lam,s1,s2):
        m=M(p,lam,[s1,s2]); t=m.t; g1=np.maximum(1-t/s1,0); g2=np.maximum((t-s2)/(1-s2),0)
        e=m.E(t); V=m.V(t); c1,c2=m.E(g1),m.E(g2); V1,V2=m.V(g1),m.V(g2); Dp=DD[p]
        D1,D2=1-e-c1,e-c2; P1=.5*(V-V1)+Dp*D1; P2=.5*(V-V2)+Dp*D2
        return dict(e=e,V=V,c1=c1,c2=c2,V1=V1,V2=V2,D1=D1,D2=D2,P1=P1,P2=P2,mu1=min(P1,Dp*D1),mu2=min(P2,Dp*D2),D=Dp)
    def Fmin(q):
        a1,a2=.5*(q['V']-q['V1']),.5*(q['V']-q['V2']); b=q['V']-q['c1']*q['c2']; best=9
        k=np.linspace(0,1,21); K,Kp=np.meshgrid(k,k); return float((a1*K**2+q['D']*q['D1']*K+a2*Kp**2+q['D']*q['D2']*Kp-K*Kp*b).min())
    lo=[9,9,9,9,9]; cnt=[0,0,0,0]
    for it in range(60000):
        p=int(rng.choice(list(DD))); lam=rng.choice([0,1,rng.random(),rng.random()**4,1-rng.random()**4])
        u=np.sort(rng.random(2)**rng.choice([1,3,.3])); s1,s2=max(u[0],1e-6),min(u[1],1-1e-6)
        if rng.random()<.2: s2=s1
        q=parts(p,lam,s1,s2)
        lo[0]=min(lo[0],q['P1'],q['P2']); lo[1]=min(lo[1],q['mu1']+q['mu2']-(q['V']-q['c1']*q['c2'])); lo[2]=min(lo[2],Fmin(q))
        c=(0 if q['mu1']<q['P1']-1e-15 or q['V']>=q['V1'] else 1)*2+(0 if q['mu2']<q['P2']-1e-15 or q['V']>=q['V2'] else 1); cnt[c]+=1
    print('min Phi_i(1)=%.2e, min of (5.2)=%.2e, min F on the square=%.2e; number of samples in cases 1,4,3,2: %s'%(lo[0],lo[1],lo[2],cnt),flush=True)
    # local search for the minimum of (5.2) and for the maximum in Lemma 4 with few nodes
    def obj(z):
        p,lam,s1,s2=z; lam=min(max(lam,0),1); s1=min(max(s1,1e-6),1-1e-6); s2=min(max(s2,s1),1-1e-6); q=parts(p,lam,s1,s2); return q['mu1']+q['mu2']-(q['V']-q['c1']*q['c2'])
    res=9
    for rep in range(40):
        p=int(rng.choice(list(DD))); z=[p,rng.random(),rng.random(),rng.random()]; best=obj(z); sc=.2
        for k in range(400):
            y=[p]+[v+sc*rng.normal() for v in z[1:]]; v=obj(y)
            if v<best: best,z=v,y
            elif k%30==29: sc*=.7
        res=min(res,best)
    print('local search: min of mu_1+mu_2-(V-g1g2) = %.3e'%res)
