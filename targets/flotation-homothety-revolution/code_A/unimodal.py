# Curated by Paata Ivanisvili
# key step for general planar K = -K: Q = rho^2 with one max and one min per half-turn  =>  |E_+|^2-|E_-|^2 has exactly 2 sign changes
import numpy as np
rng=np.random.default_rng(3); N=3000
def sc(v,tol):
    s=np.sign(np.where(np.abs(v)<tol,0,v)); s=s[s!=0]
    return int((s!=np.roll(s,1)).sum())
def body():
    while True:
        phi=np.arange(2*N)*np.pi/N; h=np.ones_like(phi); h1=np.zeros_like(phi)
        for k in range(2,6):
            a,b=rng.normal(size=2)*0.5/(4*k*k-1)
            h+=a*np.cos(2*k*phi)+b*np.sin(2*k*phi); h1+=2*k*(-a*np.sin(2*k*phi)+b*np.cos(2*k*phi))
        h2=np.gradient(h1,phi)
        if (h+h2)[5:-5].min()<0.05: continue
        X=np.stack([h*np.cos(phi)-h1*np.sin(phi),h*np.sin(phi)+h1*np.cos(phi)],1)
        T=np.array([[1,rng.uniform(-1,1)],[0,rng.uniform(1.0,2.5)]]); return X@T.T
res={}
for trial in range(400):
    P=body(); Q=(P**2).sum(1); n0=sc(np.diff(np.append(Q,Q[0]))[:N],1e-9)
    x,y=P[:,0],P[:,1]; PP=np.vstack([P,P,P[:1]]); cr=PP[:-1,0]*PP[1:,1]-PP[:-1,1]*PP[1:,0]; S=np.append(0,np.cumsum(cr)); area=S[2*N]/2
    for D in (0.02,0.1,0.25,0.4):
        i=np.arange(N); lo=i.astype(float); hi=i+float(N)
        def pt(u):
            k=np.minimum(u.astype(int),4*N-1); f=(u-k)[:,None]; return PP[k]*(1-f)+PP[k+1]*f, S[k]+(u-k)*cr[k]
        for _ in range(45):
            mid=(lo+hi)/2; E,s=pt(mid); A=(s-S[i])/2-(PP[i,0]*E[:,1]-PP[i,1]*E[:,0])/2
            big=A>D*area; hi=np.where(big,mid,hi); lo=np.where(big,lo,mid)
        E,_=pt((lo+hi)/2); d=(E**2).sum(1)-Q[:N]
        n1=sc(d,1e-6); res.setdefault((n0,n1),0); res[(n0,n1)]+=1
print("(sign changes of rho' per half-turn, sign changes of h_{K_delta}' per half-turn): count"); print(dict(sorted(res.items())))
