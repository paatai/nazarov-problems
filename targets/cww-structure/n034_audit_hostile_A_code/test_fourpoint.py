# Curated by Paata Ivanisvili
import numpy as np, random
from mpmath import mp, mpf, log, sqrt, exp, quad, diff
from ivec import IV,S3 as S3i
from own_fourpoint import fi_low, certB
mp.dps=50
S3=sqrt(mpf(3))
def geo(a,b):
    h=(b-a)/2; mu=(a+b)/2; d=1+h*h; return h,mu,d
def M(a,b):
    h,mu,d=geo(a,b); return mu/sqrt(d)
def P(a,b):
    h,mu,d=geo(a,b); m=mu/sqrt(d); return log(1+b*h)-mpf(3)/2*log(d)+(a*a-m*m)/2
def R(a,b): return P(b,a)
phi=lambda x: exp(-x*x/2)
def omega(a,b):
    h,mu,d=geo(a,b); m=mu/sqrt(d); return phi(m)*h*h*mu*(3-mu*mu+3*h*h)/(4*d**mpf('3.5'))
random.seed(3); mx=0
for it in range(200):
    T=mpf(0.732)*mpf(10)**(-3*random.random()*random.randint(0,1)); H=mpf(random.random()); r=sorted([random.random(),random.random()]); 
    y1=S3-T; q=S3-T*(1-H); y2=S3-T*(1-H*mpf(r[0])); y3=S3-T*(1-H*mpf(r[1]))
    F=R(y1,q)-R(y2,q)-R(M(y1,y3),M(y2,q))+P(M(y1,q),M(y2,y3))
    ex=F/((y2-y1)*T**3*H**2)
    lo=fi_low(IV(np.array([float(T)])),IV(np.array([float(H)])),IV(np.array([r[0]])),IV(np.array([r[1]])),200)[0]
    mx=max(mx,abs(float(ex)-lo)); assert lo<=float(ex)+1e-12, (ex,lo)
print("max |exact-average lower bound| on thin boxes:",mx)
# (B') identities
for it in range(5):
    p=mpf(1)+mpf(0.7)*random.random(); q=p+(S3-p)*random.random()
    g=lambda y: exp(P(p,y))
    lhs=-diff(g,q,2); om_b=diff(lambda y: omega(p,y),q)
    print(float(lhs-2*om_b/phi(p)), float(exp(R(p,q))-1-2*quad(lambda y: omega(y,q),[p,q])/phi(q)))
    T=S3-p; k=(q-p)/(2*T); h=T*k; tb=1-k; mu=S3-T*tb; d=1+h*h; m=mu/sqrt(d); c=tb*(S3+mu)+3*T*k*k; V=d-mu*h; Mb=V/(2*d**1.5)
    br=T*k*c*(1/(2*mu)-m*Mb-mpf(3.5)*h/d)+c+k*(3*h-mu)
    print(float(phi(m)*mu*br/(4*d**mpf(3.5))-om_b/(T*T*k)))
