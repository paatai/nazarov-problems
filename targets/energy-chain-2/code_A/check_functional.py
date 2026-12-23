"""Curated by Paata Ivanisvili.  Checks (evidence only) of the algebra behind the comparison functional.
Chain v_k' = v_{k-1}^2 - v_k v_{k+1};  Q_k - Q_{k-1} = v_k^2, Q_k' = -2 v_k^2 v_{k+1};
phi_k = exp(-(Q_k - k + (2+sigma)s)/kappa);  J = sum phi_k (1 + Lam (1 - S(v_k)))."""
import numpy as np
V=2.0
def S(v):  return np.where(v<=V, v, V+V*np.log(np.maximum(v,V)/V))
def Sp(v): return np.where(v<=V, 1.0, V/np.maximum(v,V))
def q(v):  return np.where(v<=V, .5*v*v, 2*V*v-1.5*V*V)
def g(v):  return np.where(v<=V, 2/3*v**3-3*v*v+7/3, 2/3*V**3-3*V*V+7/3)
def I2(a,b,kap):
    y=(b*b-1)/kap; e=np.exp(-y)
    return (2*a*a*b-2)*(1-S(a)) + kap*(Sp(a)*a*b-Sp(b)*a*a*e) + kap*(q(a)-1.5) - kap*e*(q(b)-1.5)
def I1(a,b,kap):
    y=(b*b-1)/kap; e=np.exp(-y)
    return 2*a*a*b-2 -3*kap*(1-e) + g(a)-e*g(b)
# 1. identity on random states with decaying weights at both ends
rng=np.random.default_rng(1)
for trial in range(4):
    n=400; kap=30.; Lam=7.; sig=.01
    v=rng.uniform(0,2.6,n+2)*rng.choice([0,1,1],n+2); v[:150]*=.35; v[250:]=v[250:]+1.3   # left: density < 1, right: > 1
    Q=np.cumsum(v**2)[1:]              # sites 1..n+1
    vv=v[1:]; k=np.arange(1,n+2); ph=np.exp(-(Q-k-(Q-k).min())/kap)
    a=vv[:-1]; b=vv[1:]; am=v[:-2]; p=ph[:-1]
    dJ=np.sum(p*((2*a*a*b-2-sig)*(1+Lam*(1-S(a)))+kap*Lam*Sp(a)*(a*b-am**2)))     # kappa * J'
    base=np.sum(p*(Lam*I2(a,b,kap)+I1(a,b,kap)-sig*(1+Lam*(1-S(a)))))
    print("identity: kappa J' = %.8e, sum of phi*I = %.8e, end weights %.1e %.1e"%(dJ,base,ph[0],ph[-1]))
# 2. dissipation form D <= 0
x=np.concatenate([np.linspace(0,6,601),np.geomspace(6,1e4,400)]); A,Bm=np.meshgrid(x,x,indexing='ij')
D=Sp(A)*A*Bm-Sp(Bm)*A*A+q(A)-q(Bm); print("max of D:",D.max())
# 3. pointwise inequality for b <= B = kappa^0.45, and size for b >= B
for kap in (1e4,1e5,1e6,1e8):
    for Lam in (kap**.1,kap**.25):
        B=kap**.45
        a=np.concatenate([np.linspace(0,3,3001),np.geomspace(3,30*np.sqrt(kap),1500)])
        b=np.concatenate([np.linspace(0,3,3001),np.geomspace(3,B,800)])
        A,Bm=np.meshgrid(a,b,indexing='ij'); F=Lam*I2(A,Bm,kap)+I1(A,Bm,kap)
        i=np.unravel_index(F.argmax(),F.shape)
        near=(A>2)|(Bm>2)
        b2=np.geomspace(B,30*np.sqrt(kap),800); A2,B2=np.meshgrid(a,b2,indexing='ij'); F2=Lam*I2(A2,B2,kap)+I1(A2,B2,kap)
        r=F2/(Lam*kap*(1-np.exp(-(B2**2-1)/kap))*B2)
        print("kappa=%.0e Lam=%7.2f  max F*Lam (b<=B)=%.3f at a=%.4f b=%.4f | max F outside [0,2]^2 = %.3g | b>=B: max F/(Lam kappa (1-e^-y) b)=%.3f"
              %(kap,Lam,F.max()*Lam,a[i[0]],b[i[1]],F[near].max(),r.max()))
