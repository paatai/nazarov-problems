# Curated by Paata Ivanisvili
# Lemma 7.1, inequality (7.8): lambda_max+lambda_min of D^2(F o y) against beta/4, random admissible data
import numpy as np
rng=np.random.default_rng(1)
def smoothstep(x):
    # chi_0: 1 for t<=1, 0 for t>=2, C^infty
    f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-300)),0.0)
    return f(2-x)/(f(2-x)+f(x-1))
def k_num(eps):
    t=np.linspace(1,2,200001)
    k=2*smoothstep(t)*((t**2+eps**2)**.25-1)
    k1=np.gradient(k,t); k2=np.gradient(k1,t)
    return t,k,k1,k2
t,k,k1,k2=k_num(1e-9)
C0=max(1,abs(k).max(),abs(k1).max(),abs(k2[5:-5]).max()); print('C0',C0)
R=.05;d0=.01;a=1/(40*C0)
for n in (3,4,5):
  s1=1/(400*np.sqrt(n))
  T=1/(a*s1*R);eps=(4*T)**-2
  worst=[9,9]
  for it in range(60000):
    e3=np.zeros(n);e3[2]=1;e1=np.zeros(n);e1[0]=1
    S=rng.normal(size=(n,n));S=(S+S.T)/2;S/=np.linalg.norm(S,2)
    if rng.random()<.5:
      v=rng.normal(size=n);v/=np.linalg.norm(v);S=-np.outer(v,v)
    H=s1*np.outer(e3,e3)+d0*s1*S
    z=rng.normal(size=n);z*=np.sqrt(n)*s1/np.linalg.norm(z)
    Dy=np.eye(n)+np.outer(e1,z)
    yh=rng.normal(size=n)
    if rng.random()<.3: yh=e3+1e-2*rng.normal(size=n)
    if rng.random()<.2: yh=-e1+1e-3*rng.normal(size=n)
    yh/=np.linalg.norm(yh)
    if rng.random()<.8:
      tt=10**rng.uniform(np.log10(eps)-2,0)
      mu=(tt**2+eps**2)**-.75
      kk1=tt*mu;kk2=mu*(eps**2-.5*tt**2)/(tt**2+eps**2);b=a*s1*mu;reg=0
    else:
      j=rng.integers(5,len(t)-5);tt=t[j];kk1=k1[j];kk2=k2[j];b=0;reg=1
    P=np.outer(yh,yh)
    D2=a*s1*(kk2*P+kk1/tt*(np.eye(n)-P))
    g=a*s1*R*kk1*yh
    M=(1+g[0])*H+Dy.T @ D2 @ Dy
    ev=np.linalg.eigvalsh(M);beta=max(s1,b)
    q=(ev[-1]+ev[0])/beta
    worst[reg]=min(worst[reg],q)
  print(n,'min (lmax+lmin)/beta: inside',worst[0],' annulus',worst[1],' needed 0.25')
  # critical point, saddle eigenvalues
  from math import sqrt
  lo,hi=sqrt(2)*eps,1.0
  f=lambda u:u*(u*u+eps*eps)**-.75-T
  for _ in range(300):
    m=(lo*hi)**.5
    if f(m)>0: lo=m
    else: hi=m
  tp=lo;mu=(tp**2+eps**2)**-.75;kk2=mu*(eps**2-.5*tp**2)/(tp**2+eps**2)
  print('   t+/eps',tp/eps,' a2/a1',-kk2/mu,' eps',eps)
