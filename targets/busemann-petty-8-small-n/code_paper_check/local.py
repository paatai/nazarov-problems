# Curated by Paata Ivanisvili
# numbers in Section 8 of the paper
from math import *
eta=lambda n:min(1/(7*n),8*log(n)/(5*n*n)); eps=lambda n:min(1/(4*n*(n+6)),53*log(n)/(20*n**3))
c=lambda z:(1+z*z)*exp(7*z+.25*exp(2*z)*z*z)
bad=[];w1=w2=9;wC=0
for n in list(range(3,20001))+[10**5,10**6]:
    e=eta(n);T=(1+e)**(n-1);t=T-1
    if not(T<1.154 and t<.154 and t<=1.0755*(n-1)*e+1e-15): bad.append((n,'8.3'))
    if not((T/14)**2<=.0068 and .5*t*T<=.0889 and t*(1+e)/(n-1)<=.162/n): bad.append((n,'8.5'))
    ts=(n+1)*t;Cs=(exp(ts)-1-ts)/ts**2;wC=max(wC,e*Cs)
    if not 15*1.154*(n-1)/(n+3)<2*n+16: bad.append((n,'8.8'))
    # v^2 <= .096(1+v^2)+.162/n[15T/(n+3)+3Tv+.63(1+v)^2]
    a=1-.096-.162/n*.63;b=.162/n*(3*1.154+1.26);k=.096+.162/n*(15*1.154/(n+3)+.63);v=(b+sqrt(b*b+4*a*k))/(2*a)
    w1=min(w1,3*(n+3)/(n-1)-(3.462*v+.63*(1+v)**2))
    E=eps(n);assert E*(n+1)<=1/27+1e-15;z=E*(.556*n+1.556);w2=min(w2,(eta(n)-expm1(z))/eta(n))
print('failures',bad,'max eta C*',wC,'(8.8) smallest gap',w1,'(b) smallest relative gap',w2)
h=.054
print('c(.1)',c(.1),'.0262*c',.0262*c(.1),'steps',.0131*c(.054),.0131*c(.0193),c(.0151), 1/27/sqrt(2), 1/54/sqrt(2))
# Lemma 8.2, numerically for random H
import numpy as np
rng=np.random.default_rng(1)
for n in (3,6,10):
    H=rng.normal(size=n);H-=H.mean();H*=.08/np.linalg.norm(H);g=rng.normal(size=(2000000,n));w=g/np.linalg.norm(g,axis=1)[:,None];tau=1.0
    s=np.exp(2*tau*H);q=(w*w*s).sum(1);dW=-(w*w*s*H).sum(1)/q**1.5;hh=.08
    print(n,'lower',-dW.mean(),2*tau*hh**2*(n-1)/(n*(n+2))*exp(-2*hh-.25*exp(2*hh)*hh**2),'upper',abs(dW).mean(),exp(5*hh)*(1+hh**2)*hh*sqrt(2/(n*(n+2))))
