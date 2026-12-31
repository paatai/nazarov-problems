# Curated by Paata Ivanisvili
# New rate (2/(17p)) d^{1-1/p} (and with the exact exponent) against Cortooms' (p-1)/(256 p^2) d/(1+floor(log2 d))^2; vector valued averaging identity; example of Remark (i)
import numpy as np, math
def ratio(p,ld,exact=False):
    L=1+math.floor(ld); ex=(1-2/math.pi*math.asin(1/p)) if exact else 1-1/p; return (2/(17*p))*2**(ld*(ex-1))/((p-1)/(256*p*p)/L**2)
for p in (2.0001,2.5,3,4,6,10):
    ld=0.0; last=None
    while ld<2000:
        if ratio(p,ld)>=1: last=ld
        ld+=.01 if ld<200 else .1
    print("p",p,"new bound >= Cortooms' bound for all log2 d up to about",round(last,1) if last<1999 else ">2000")
print("min ratio over p in [2,200], d<=2^32:",min(ratio(p,l) for p in np.linspace(2.0001,200,4000) for l in np.linspace(0,31.999,161)))
print("p >= log d: ratio / L^2 >=",min(ratio(max(2.0001,l*math.log(2)),l)/(1+math.floor(l))**2 for l in np.linspace(0,400,4001)))
# averaging over Gaussian vectors: E|<w,v>|^{p-2}<w,v><w2,v> = c_p |w|^{p-2}<w,w2>
rng=np.random.default_rng(0); V=rng.normal(size=(2000000,3)); w,w2=np.array([1.,-2.,.5]),np.array([.3,.7,-1.1]); p=3.4
a=V @ w; b=V @ w2; lhs=(abs(a)**(p-2)*a*b).mean(); g=abs(V[:,0])**p; print("averaging identity:",lhs,g.mean()*np.linalg.norm(w)**(p-2)*(w @ w2))
# Remark (i), one factor on the cube with m variables: |g|^{2/p} sgn g, g = sum/sqrt(m); quotient -> 4(p-1)/p^2
from scipy.special import gammaln
for p in (3.,8.):
    for m in (100,10000,1000000):
        x=np.arange(m+1.); lw=gammaln(m+1)-gammaln(x+1)-gammaln(m-x+1)-m*np.log(2); wt=np.exp(lw); y=(m-2*x)/np.sqrt(m); f=np.sign(y)*abs(y)**(2/p); fu=np.append(f[1:],0); fd=np.insert(f[:-1],0,0); Nf=.5*((m-x)*(f-fu)+x*(f-fd)); print("p",p,"m",m,(wt*abs(f)**(p-2)*f*Nf).sum()/(wt*abs(f)**p).sum(),"limit",4*(p-1)/p**2)
