# Curated by Paata Ivanisvili
# check of (2.1) and of |q'/q -+ iS/2| <= |F| for q = P(e^{it}), P sparse with zeros inside and outside the disc
import numpy as np
rng=np.random.default_rng(3); mx=0; viol=0
for it in range(200):
    K=int(rng.integers(2,14)); co=(rng.normal(size=K+1)+1j*rng.normal(size=K+1))*(rng.random(K+1)<.7)*np.exp(rng.normal(size=K+1)); co[0]=1;co[-1]=rng.normal()+.3j
    S=K; r=np.roots(co[::-1]); a=np.angle(r); b=-np.log(abs(r))          # zeros a+ib+2 pi j
    t=rng.random(50)*2*np.pi; z=np.exp(1j*t); P=np.polyval(co[::-1],z); dP=1j*z*np.polyval(np.polyder(co[::-1]),z); ld=dP/P-1j*S/2   # q'/q with frequencies shifted to [-S/2,S/2]
    # sums over j: sum_j 1/(t-w-2 pi j) = (1/2)cot((t-w)/2)
    cot=lambda x:1/np.tan(x/2)/2
    w=a+1j*b; ws=a-1j*abs(b)
    lhs=sum(cot(t-x) for x in w); Fs=sum(cot(t-x) for x in ws)-1j*S/2      # F = (q#)'/q# - iS/2
    mx=max(mx,np.abs(lhs-ld).max()/np.abs(ld).max()); viol+=((np.abs(ld-1j*S/2)>np.abs(Fs)*(1+1e-9))|(np.abs(ld+1j*S/2)>np.abs(Fs)*(1+1e-9))|(Fs.imag>-S/2+1e-9)).sum()
print("max relative error of the product formula",mx,"violations of (a),(b) on R:",viol,"of",200*50)
