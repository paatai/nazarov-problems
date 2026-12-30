# Curated by Paata Ivanisvili
# k=2: f1=P e^{iSz/2}, f2=Q e^{-iSz/2}, N=Wr(f1,f2)=P Q'-P'Q-iS P Q (normalised monic). Test |W(a,-a)| <= 2a prod max(|a-t|,|a+conj t|)
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); worst=0; cnt=0
for it in range(40000):
    d1=rng.integers(0,7); d2=rng.integers(0,7); S=rng.choice([0.,.3,1,3,10,30]); a=1.0; sc=rng.choice([.3,1,3])
    P=np.poly(sc*(rng.standard_normal(d1)+1j*rng.standard_normal(d1)*rng.choice([.1,1,3]))) if d1 else np.array([1.]); Q=np.poly(sc*(rng.standard_normal(d2)+1j*rng.standard_normal(d2)*rng.choice([.1,1,3]))) if d2 else np.array([1.])
    N=np.polysub(np.polymul(P,np.polyder(Q)) if d2 else np.array([0.]),np.polymul(np.polyder(P),Q) if d1 else np.array([0.])); N=np.polyadd(N,-1j*S*np.polymul(P,Q)); N=np.trim_zeros(N,'f')
    if len(N)==0 or abs(N[0])<1e-9: continue
    t=np.roots(N); f1=lambda z:np.polyval(P,z)*np.exp(1j*S*z/2); f2=lambda z:np.polyval(Q,z)*np.exp(-1j*S*z/2)
    W=abs(f1(a)*f2(-a)-f2(a)*f1(-a))/abs(N[0]); B=2*a*np.prod(np.maximum(np.abs(a-t),np.abs(a+np.conj(t)))); r=W/B; cnt+=1
    if r>worst: worst=r; info=(d1,d2,S,np.round(t,2))
print(cnt,'cases, max ratio',worst,info)
