# Curated by Paata Ivanisvili
# Floating point exploration of (A'), (B'), (FI) and Proposition 2.3 by random sampling and local minimisation (mpmath-free, longdouble/numpy).
import numpy as np
from mpmath import mp, mpf, log, sqrt, exp
import random
mp.dps=40
S3=sqrt(mpf(3))
def geo(a,b):
    h=(b-a)/2; mu=(a+b)/2; d=1+h*h; return h,mu,d
def M(a,b):
    h,mu,d=geo(a,b); return mu/sqrt(d)
def P(a,b):
    h,mu,d=geo(a,b); m=mu/sqrt(d); return log(1+b*h)-mpf(3)/2*log(d)+(a*a-m*m)/2
def R(a,b): return P(b,a)
random.seed(1)
best={'A':10**9,'B':10**9,'F':10**9,'N1':10**9,'N2':10**9}; arg={}
def upd(k,v,x):
    if v<best[k]: best[k]=v; arg[k]=[float(t) for t in x]
for it in range(40000):
    T=(S3-1)*mpf(10)**(-random.choice([0,0,0,1,2,4])*random.random())
    # points S3-T*theta
    th=sorted([random.random() for _ in range(3)],reverse=True)
    if random.random()<0.5: th=[1.0]+th[:2]
    if random.random()<0.3:
        s=10**(-3*random.random()); th=[1.0,1.0-s*random.random(),0]; th[2]=th[1]*random.random()
    y1,y2,q=[S3-T*mpf(t) for t in th]
    if y2-y1>1e-12*T:
        N=M(y1,y2)
        L=exp(R(y1,q))-2*exp(R(N,q))+exp(R(y2,q)); Rr=(1-exp(P(N,y2)))*exp(R(y1,q))
        upd('A',L/Rr,(T,)+tuple(th))
    p,y3,y4=y1,y2,q
    if y4-y3>1e-12*T:
        N=M(y3,y4)
        L=2*exp(P(p,N))-exp(P(p,y3))-exp(P(p,y4)); Rr=exp(R(y3,N))-1
        upd('B',L/Rr,(T,)+tuple(th))
    th4=sorted([random.random() for _ in range(4)],reverse=True)
    if random.random()<0.6: th4[0]=1.0
    if random.random()<0.3: th4[3]=th4[3]*random.random()**3
    y1,y2,y3,q=[S3-T*mpf(t) for t in th4]
    L=R(y1,q)-R(y2,q); Rr=R(M(y1,y3),M(y2,q))-P(M(y1,q),M(y2,y3))
    if y2-y1>1e-12*T and Rr>0: upd('F',L/Rr,(T,)+tuple(th4))
for k in ('A','B','F'): print(k,float(best[k]),arg[k])
