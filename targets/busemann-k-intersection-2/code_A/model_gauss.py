# Curated by Paata Ivanisvili
# Gauss space, conjugate exponents (1/(1-kappa), 1/kappa), critical time e^{-t}=kappa/(1-kappa): convexity in kappa of
# log||P_t g^{1-kappa}||_{1/kappa} (norm), of the quadratic and of the bilinear form.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
rng=np.random.default_rng(8)
M=140;J=80
x,w=hermegauss(M);w=w/w.sum()
P=np.zeros((J+1,M));P[0]=1;P[1]=x
for j in range(1,J):P[j+1]=(x*P[j]-np.sqrt(j)*P[j-1])/np.sqrt(j+1)
Pw=P*w
kap=np.linspace(0.04,0.48,20);h=kap[1]-kap[0]
def rf():
    a=rng.normal(size=4);b=rng.uniform(0.3,2.0,size=4);c=rng.uniform(0,6.28,size=4)
    return rng.uniform(0.1,1.5)*sum(a[i]*np.sin(b[i]*x+c[i]) for i in range(4))+rng.normal()*0.5*x
# 1D bilinear
mb=[];mq=[];mn=[]
for tr in range(400):
    H=rf();V=rf()
    lb=[];lq=[];ln=[]
    for k in kap:
        e=(k/(1-k))**np.arange(J+1)
        f=np.exp((1-k)*H);g=np.exp((1-k)*V)
        U=P.T@(e*(Pw@f))
        lb.append(np.log((w*U*g).sum())); lq.append(np.log((w*U*f).sum())); ln.append(k*np.log((w*np.abs(U)**(1/k)).sum()))
    mb.append((np.diff(lb,2)/h**2).min());mq.append((np.diff(lq,2)/h**2).min());mn.append((np.diff(ln,2)/h**2).min())
print("1D: bilinear min %.2e, quadratic min %.2e, norm min %.2e"%(min(mb),min(mq),min(mn)))
# 2D with product grid: functions on R^2 as matrices, operator tensor
M2=40;J2=34
x2,w2=hermegauss(M2);w2=w2/w2.sum()
Q=np.zeros((J2+1,M2));Q[0]=1;Q[1]=x2
for j in range(1,J2):Q[j+1]=(x2*Q[j]-np.sqrt(j)*Q[j-1])/np.sqrt(j+1)
Qw=Q*w2; W=np.outer(w2,w2); X,Y=np.meshgrid(x2,x2,indexing='ij')
E=np.add.outer(np.arange(J2+1),np.arange(J2+1))
def rf2():
    H=0
    for i in range(4):
        th=rng.uniform(0,6.28);b=rng.uniform(0.3,1.5)
        H=H+rng.normal()*np.sin(b*(np.cos(th)*X+np.sin(th)*Y)+rng.uniform(0,6.28))
    return rng.uniform(0.1,1.2)*H
mb=[];mq=[];mn=[]
for tr in range(150):
    H=rf2();V=rf2();lb=[];lq=[];ln=[]
    for k in kap:
        f=np.exp((1-k)*H);g=np.exp((1-k)*V)
        C=Qw@f@Qw.T; U=Q.T@((k/(1-k))**E*C)@Q
        lb.append(np.log((W*U*g).sum()));lq.append(np.log((W*U*f).sum()));ln.append(k*np.log((W*np.abs(U)**(1/k)).sum()))
    mb.append((np.diff(lb,2)/h**2).min());mq.append((np.diff(lq,2)/h**2).min());mn.append((np.diff(ln,2)/h**2).min())
print("2D: bilinear min %.2e, quadratic min %.2e, norm min %.2e"%(min(mb),min(mq),min(mn)))
