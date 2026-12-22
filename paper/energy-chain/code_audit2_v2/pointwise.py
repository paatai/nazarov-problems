"""Second paper audit of version 2: Lemma 6.1 on dense grids for very large kappa, and formula (7.7) on random states (own code).
F = Lambda*I + II with I=(2a^2b-2)(1-S(a))+K E+kappa e D, II=2a^2b-2-3K+g(a)-e g(b); D from the closed forms (no cancellation), K with expm1."""
import numpy as np
np.seterr(all='ignore')
S=lambda v:np.where(v<=2,v,2+2*np.log(np.maximum(v,1e-300)/2)); Sp=lambda v:np.minimum(1,2/np.maximum(v,1e-300))
q=lambda v:np.where(v<=2,v*v/2,4*v-6); g=lambda v:np.where(v<=2,2/3*v**3-3*v*v+7/3,-13/3)
def Dd(a,b):
    x,z=2-a,b-2
    return np.where((a<=2)&(b<=2),-(a-b)**2/2,np.where((a>2)&(b>2),-2/np.maximum(b,1e-9)*(a-b)**2,np.where(b<=2,-(a-2)**2-(2-b)**2/2,-(2*z*z/(z+2)+x*z+x*x/2)+x*z*(x-4)/(z+2))))
def F(a,b,xi,kap,Lam):
    y=(b*b-xi)/kap; K=-kap*np.expm1(-y); e=np.exp(-y); E=Sp(a)*a*b+q(a)-1.5
    # first term: for a near 1 and b near a the cancellation in regime A is resolved by the exact expansion (6.8)
    I=(2*a*a*b-2)*(1-S(a))+K*E+kap*e*Dd(a,b)
    return Lam*I+(2*a*a*b-2-3*K+g(a)-e*g(b)),K
rng=np.random.default_rng(1)
ok=True
for kap in(1e10,1e16,1e24,1e40):
    for Lam in(2048.,min(kap**.5,1e9)):
        B=kap**.45; r=[]
        for xi in(1,-9):
            # logarithmic grid for a,b in [1e-6, 1e4*B], plus points with b close to a
            G=np.concatenate([[0],np.geomspace(1e-6,1e4*B,900),np.linspace(0,6,601)])
            A,Bb=np.meshgrid(G,G); a=np.concatenate([A.ravel(),np.repeat(np.linspace(0,8,4001),200)]); b=np.concatenate([Bb.ravel(),np.maximum(0,np.repeat(np.linspace(0,8,4001),200)+np.tile(np.geomspace(1e-9,1,100).tolist()+(-np.geomspace(1e-9,1,100)).tolist(),4001)/kap**.25)])
            f,K=F(a,b,xi,kap,Lam); low=b<B
            hi=(f/(Lam*K*b))[~low].max(); lo=f[low].max(); r.append((lo*Lam if xi==1 else lo/Lam,hi))
        good=r[0][0]<=200 and r[0][1]<=91 and r[1][1]<=91; ok&=good
        print(f"kappa={kap:.0e} Lambda={Lam:.3g} B={B:.2e}: xi=1: sup Lambda*F (b<B) = {r[0][0]:8.3f} (<=200), sup F/(Lambda K b) (b>=B) = {r[0][1]:6.3f} (<=91); xi=-9: sup F/Lambda (b<B) = {r[1][0]:8.3f}, sup F/(Lambda K b) = {r[1][1]:6.3f} (<=91)  {'ok' if good else 'FAIL'}")
# (7.7): random states on k1-1..k2+1, derivative of J computed from the definition by the chain rule
mx=0
for _ in range(3000):
    n=rng.integers(1,9); v=np.exp(rng.normal(size=n+3)*rng.choice([.3,1,2])); v[rng.random(n+3)<.1]=0   # v_{k1-1},...,v_{k2+2}
    xi=rng.choice([1,-9],size=n+1); kap=10**rng.uniform(0.5,3); Lam=10**rng.uniform(0,2); sig=rng.uniform(0,5)
    Q0=rng.normal(); Q=np.concatenate([[Q0],Q0+np.cumsum(v[1:n+2]**2)]); ze=np.concatenate([[rng.normal()],np.zeros(n+1)]); ze[1:]=ze[0]+np.cumsum(xi)
    ph=np.exp(-(Q-ze)/kap)                       # indices k1-1..k2+1 -> 0..n+1 ; v index the same
    vv,vn=v[1:n+1],v[2:n+2]; vp=v[0:n]
    dv=vp**2-vv*vn; dph=ph[1:n+1]*(2*vv**2*vn-2-sig)/kap
    kJ=kap*np.sum(dph*(1+Lam*(1-S(vv)))-ph[1:n+1]*Lam*Sp(vv)*dv)
    H=lambda w:Lam*kap*(q(w)-1.5)-3*kap+g(w)
    s=sum(ph[k]*(lambda a,b,x:(Lam*((2*a*a*b-2)*(1-S(a))+kap*(Sp(a)*a*b-np.exp(-(b*b-x)/kap)*Sp(b)*a*a)+kap*(q(a)-1.5)-kap*np.exp(-(b*b-x)/kap)*(q(b)-1.5))+2*a*a*b-2-3*kap*(1-np.exp(-(b*b-x)/kap))+g(a)-np.exp(-(b*b-x)/kap)*g(b)))(v[k],v[k+1],xi[k]) for k in range(1,n+1))
    J=np.sum(ph[1:n+1]*(1+Lam*(1-S(vv))))
    Bd=-kap*Lam*ph[1]*Sp(v[1])*v[0]**2+kap*Lam*ph[n+1]*Sp(v[n+1])*v[n]**2-ph[1]*H(v[1])+ph[n+1]*H(v[n+1])
    if not np.isfinite(kJ+s+Bd): continue
    scale=1e-300+abs(kJ)+abs(s)+abs(sig*J)+abs(Bd)+kap*Lam*np.sum(ph[1:n+1]*(1+vv**2)); mx=max(mx,abs(kJ-(s-sig*J+Bd))/scale)
print(f"(7.7) on 3000 random states: largest relative residual {mx:.1e}")
print('ALL OK' if ok and mx<1e-10 else 'PROBLEM')
