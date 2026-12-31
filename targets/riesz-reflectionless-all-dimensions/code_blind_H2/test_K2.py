# Curated by Paata Ivanisvili
# Numerical test of (K2): sup |Phi_1|/MM over random triples in all four regimes, for s', e near the limit values, and the identity Phi_1(e_1,y;z) <-> (1.2).
import numpy as np
rng=np.random.default_rng(2)
def test(s,dlt,C=0.075,a=1.0,tau=4.0,n=400000,d=3):
    sp=4-s-dlt; e=(3*s-4)/2+dlt; Q=2-s; dl=5-2*s-sp; q=(sp-1)/2; sg=(s+sp)/2; A0=s+sp+2*e; a1=e-dl; a2=s+2-sp; al=6-s-sp
    assert 2<sp<4-s and e>0 and 2*s<sp+2*e<2+s and max(a1,a2)<A0-2*s and min(al,sp+e-1)>s
    tau0=max(a1,a2); th=min(al,sp+e-1); e0=s; eta=sg-2*Q; assert 0<eta and e0<sg and 2*Q<=e0+1e-12
    P=lambda x,y:np.linalg.norm(x,axis=1)**(sp-s-2)*np.linalg.norm(y,axis=1)**(dl-e)*C*(((y-a*x)**2).sum(1)+tau*(x**2).sum(1))**-Q
    def pts():   # norms and mutual distances over many scales
        u=rng.normal(size=(n,3,d)); u/=np.linalg.norm(u,axis=2,keepdims=True); r=10**(-8*rng.random((n,3))**2); p=u*r[:,:,None]
        k=rng.random(n)<0.6; i,j=rng.integers(0,3,n),rng.integers(0,3,n); w=rng.normal(size=(n,d)); w*=(10**(-7*rng.random(n))*np.linalg.norm(p[np.arange(n),i],axis=1))[:,None]; m=k&(i!=j); p[np.arange(n)[m],j[m]]=p[np.arange(n)[m],i[m]]+w[m]; return p
    p=pts(); x,y,z=p[:,0],p[:,1],p[:,2]; nz=np.linalg.norm(z,axis=1); dyz=np.linalg.norm(y-z,axis=1); dxz=np.linalg.norm(x-z,axis=1); dxy=np.linalg.norm(x-y,axis=1)
    Phi=nz**(dl-e)*(P(x,y)*dyz**(-2*Q)-P(y,x)*dxz**(-2*Q))
    N=np.linalg.norm(p,axis=2); o=np.argsort(N,axis=1); ar=np.arange(n); X=[p[ar,o[:,i]] for i in range(3)]; R1,R2,R=[N[ar,o[:,i]] for i in range(3)]; ds=np.sort(np.stack([dyz,dxz,dxy]),axis=0); r1,r2=ds[0],ds[1]; d12=np.linalg.norm(X[0]-X[1],axis=1); d23=np.linalg.norm(X[1]-X[2],axis=1); b=2*e
    A=(R2>=R/8)&(R1>=R/16); B=(R2>=R/8)&(R1<R/16); Cc=(R2<R/8)&(R1>=R2/8); D=(R2<R/8)&(R1<R2/8)
    MM=np.where(A,R**-b*(r1*r2)**-sg*(r1/r2)**eta,np.where(B,R**-A0*(R/R1)**tau0*(R/d23)**e0,np.where(Cc,R**-th*R2**(th-A0)*(R2/d12)**e0,R**-th*R2**(th-A0)*(R2/R1)**tau0)))
    q_=np.abs(Phi)/MM; return [float(np.nanmax(q_[c])) for c in (A,B,Cc,D)],[int(c.sum()) for c in (A,B,Cc,D)]
for s in (4/3,1.3712,1.4012,1.49):
    for dlt in (0.02,0.002): print('s=%.4f delta=%.3f: max |Phi_1|/MM in regimes A,B,C,D:'%(s,dlt),['%.3g'%v for v in test(s,dlt)[0]],test(s,dlt)[1])
