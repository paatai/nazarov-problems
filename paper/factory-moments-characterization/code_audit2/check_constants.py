# Curated by Paata Ivanisvili
"""Control of the elementary inequalities of Sections 2, 3 and 7 at 2,000,000 random points, many of them close to 0, 1 and 1/2 (floating point,
not used in any proof).  Printed: the extreme values of the quotients or differences, with the bound that the paper claims."""
import numpy as np
rng=np.random.default_rng(11); n=2_000_000
def pts(k):
    u=rng.random(k); c=rng.integers(0,4,k)
    p=np.where(c==0,u,np.where(c==1,10.0**(-9*u),np.where(c==2,1-10.0**(-9*u),.5+(u-.5)*1e-3)))
    return np.clip(p,1e-12,1-1e-12)
v=lambda p:p*(1-p); th=lambda p:np.arcsin(np.sqrt(p))
p,y=pts(n),pts(n); near=rng.random(n)<.5
y=np.where(near,np.clip(p*(1+rng.normal(size=n)*10.0**(-3*rng.random(n))),1e-12,1-1e-12),y)
s=abs(th(p)-th(y)); d=abs(p-y)
print("(2.1) lower",np.max(4/np.pi**2*s*np.maximum(s,np.sqrt(v(p)))-d),"upper",np.max(d-s*(2*np.sqrt(v(p))+s)))
D=p*np.log(p/y)+(1-p)*np.log1p((y-p)/(1-y)); ok=d>1e-6*np.minimum(p,1-p)
print("(2.2)",np.min((D/s**2)[ok&(D>1e-13)]),np.max((D*v(y)/d**2)[ok&(D>1e-13)]))
m=2.0**rng.integers(0,40,n); Dn=np.maximum(np.sqrt(v(p)/m),1/m)
ss=s*np.sqrt(m); print("(a)",np.max(d/((2*ss+ss**2)*Dn))," (b)",np.max((ss/np.maximum(1,d/Dn))/3))
l=np.log(p/(1-p))-np.log(y/(1-y)); t=np.minimum(1,1/np.maximum(abs(l),1e-300))
K=np.log(p*np.exp(t*np.log(p/y))+(1-p)*np.exp(t*(np.log1p(-p)-np.log1p(-y))))
good=(D>1e-9)&(abs(l)>1e-3)
print("Lemma 2.1(a): K/(tD) max",np.max((K/(t*D))[good]),"(<=9); D/(t l^2 v/2e) min",np.min((D/(t*l*l*v(p)/(2*np.e)))[good]))
c1=(l<-1)&(p<=.5); L=np.log1p(-p)-np.log1p(-y); print("Lemma 3.4 case 1: L/D max",np.max((L/D)[c1]),"(<=36)")
# Lemma 2.2: |z|/s and s^N
N=2.0**rng.integers(0,34,n); rho=4*np.maximum(np.sqrt(v(p)/N),1/N); z=p+rho*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
S=abs(z)+abs(1-z); print("Lemma 2.2: N log s max",np.max(N*np.log(np.maximum(S,1))),"(<=64); ||z|/s-p|/rho max",np.max(abs(abs(z)/S-p)/rho),"(<=3)")
# Lemma 7.1(b)
q=pts(n)/2; w=q*(1+.25*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))); print("Lemma 7.1(b): |1-z|-(1-p)^(1/2) max",np.max(abs(1-w)-np.sqrt(1-q)))
print("(4+k)^-2 sum",sum((4+k)**-2. for k in range(1,10**6)))
