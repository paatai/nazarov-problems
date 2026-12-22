# Curated by Paata Ivanisvili
# Complex-time Gauss model (large-n limit of T_k on even functions): multiplier (-1)^m r^{2m} on H_{2m}, r^2=kappa/(1-kappa).
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
rng=np.random.default_rng(9)
M=200;J=120
x,w=hermegauss(M);w=w/w.sum()
P=np.zeros((J+1,M));P[0]=1;P[1]=x
for j in range(1,J):P[j+1]=(x*P[j]-np.sqrt(j)*P[j-1])/np.sqrt(j+1)
Pw=P*w
jj=np.arange(J+1)
kap=np.linspace(0.04,0.5,24);h=kap[1]-kap[0]
mins=[];mx=[];cnt=0;negU=0
for tr in range(400):
    a=rng.normal(size=4);b=rng.uniform(0.3,2.0,size=4)
    H=rng.uniform(0.1,1.5)*sum(a[i]*np.cos(b[i]*x) for i in range(4))+rng.normal()*0.15*x**2  # even
    c=np.abs(Pw@np.exp(H))
    if c[-6:].max()/c.max()>1e-10: continue
    v=[]
    for k in kap:
        r2=k/(1-k)
        mult=np.where(jj%2==0,(-1.0)**(jj//2)*r2**(jj/2),0.0)
        f=np.exp((1-k)*H);U=P.T@(mult*(Pw@f))
        if U.min()<0: negU+=1
        v.append(k*np.log((w*np.abs(U)**(1/k)).sum())-(1-k)*np.log((w*np.exp(H)).sum()))
    v=np.array(v);cnt+=1
    mins.append((np.diff(v,2)/h**2).min());mx.append(v.max())
print("complex-time Gauss model: bodies",cnt,"min second derivative %.2e"%min(mins),"max Psi %.3e"%max(mx),"negU",negU)
