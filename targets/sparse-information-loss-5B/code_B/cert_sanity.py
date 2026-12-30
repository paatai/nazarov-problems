# Curated by Paata Ivanisvili
# Independent test of the whole construction (m=2,n=1,i=1) on concrete functions nu = sums of Gaussians:
# (a) -w_x(x,0) = c*(alpha*A+beta*C) by direct double integration, (b) w_xx+w_tt >= 0, (c) -w_t >= 0, by finite differences of w itself.
import numpy as np, json, sys
from cert_check import bn
from fractions import Fraction
import mpmath as mp
z=json.load(open(sys.argv[1])); lam=np.array(z['lam']); N=z['N']; r1=z['r1']; kap=z['kappa']; jt=z['jt']; G=np.array([[float(t) for t in r] for r in z['gamma']]); NM=70
al=Fraction(z['alpha']); alf=float(al); be=2*np.sqrt(2)-(1+np.sqrt(2))*alf; b=np.array([float(t) for t in bn(mp.mpf(al.numerator)/al.denominator,NM)])
C=np.zeros((NM+1,len(lam))); C[1:N+1]=G*(r1**np.arange(1,N+1))[:,None]; C[N+1:,jt]=kap*r1**np.arange(N+1,NM+1)
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
K=7; c=np.sort(rng.uniform(-3,3,K)); sg=10**rng.uniform(-1.6,-.4,K); m=rng.uniform(.2,2,K)
T=np.exp(np.linspace(np.log(1e-8),np.log(1e8),6001)); dT=np.log(T[1]/T[0])*T
def w(x,t):
    s=np.sqrt(sg[None,:]**2+2*T[:,None]); xi=(x-c[None,:])/s; ph=m*np.exp(-xi**2/2)/(np.sqrt(2*np.pi)*s); q=np.sqrt(2*T)[:,None]/s
    h0=np.ones_like(xi); h1=xi.copy(); v=t*t/T; E=np.exp(-np.outer(v,lam)); tot=0; qp=1.
    for n in range(NM+1):
        h=h0 if n==0 else h1
        U=(ph*qp*h).sum(1); p=b[n]+((1-E)*C[n]).sum(1); tot=tot+p*U*U
        if n>=1: h0,h1=h1,(xi*h1-np.sqrt(n)*h0)/np.sqrt(n+1)
        qp=qp*q
    return (tot*np.exp(-v/4)/np.sqrt(T)*dT).sum()
xs=np.linspace(-3.5,3.5,9); d=1e-3
yy=np.linspace(-9,9,6001); dy=yy[1]-yy[0]; nu=(m*np.exp(-(yy[:,None]-c)**2/(2*sg**2))/(np.sqrt(2*np.pi)*sg)).sum(1)
def Vdir(x,t=.02):   # smooth truncation t of the kernel of the NATURAL extension is not elementary; compare at a point outside the bulk by plain integration
    a=x-yy; tot=0
    for i in range(len(yy)):
        if nu[i]<1e-14: continue
        dd=yy[i]-yy; R=(a[i]**2+dd**2); k=(alf*a[i]+be*dd)/R**1.5; tot+=nu[i]*(k*nu).sum()
    return tot*dy*dy/(2*np.sqrt(np.pi))
for x in (-5.0,4.6,6.0): print('x',x,'-w_x(x,0+)',-(w(x+d,1e-5)-w(x-d,1e-5))/(2*d),'direct',Vdir(x))
bad=0; res=[]
for x in xs:
    for t in (.03,.1,.3,1.,3.):
        h=t*.02; w0=w(x,t); L=(w(x+h,t)+w(x-h,t)+w(x,t+h)+w(x,t-h)-4*w0)/h**2; s=-(w(x,t+h)-w(x,t-h))/(2*h); res.append((L*t/s,s,x,t))
res.sort(); print('min of t*Laplace(w)/s:',res[:3],'max',res[-1][0]); print('min s',min(r[1] for r in res))
