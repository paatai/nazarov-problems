# Curated by Paata Ivanisvili
# (7.3) with the exact Green function of a square (map w = sn^2), side of y on the real axis
import numpy as np
from scipy.special import ellipj, ellipk
m=.5;K=ellipk(m)
def w(z):
    s,c,d,_=ellipj(z.real,m);s1,c1,d1,_=ellipj(z.imag,1-m);D=c1**2+m*s**2*s1**2
    a=s*d1/D;b=c*d*s1*c1/D
    return a*a-b*b,2*a*b
rng=np.random.default_rng(1); res=[]
for rho in (0.25*K,0.1*K,0.02*K,1e-3*K,1e-4*K):
    for f in (1/16,1/32,1/256,1/4096):
        h=f*rho;y=rho; N=200000
        t=np.exp(rng.uniform(np.log(h/100),np.log(1.4*K),N));ph=np.where(rng.random(N)<.5,rng.uniform(0,np.pi,N),np.pi*rng.integers(0,2,N)+0*t); 
        k=rng.random(N)<.5; ang=10**rng.uniform(-6,-.3,N); ph=np.where(k,np.where(rng.random(N)<.5,ang,np.pi-ang),rng.uniform(0,np.pi,N))
        x=t*np.cos(ph)+1j*t*np.sin(ph); z=y+x; ok=(z.real>0)&(z.real<K)&(z.imag>0)&(z.imag<K); x=x[ok];z=z[ok];t=t[ok]
        eta=np.minimum(np.minimum(z.real,K-z.real),np.minimum(z.imag,K-z.imag))
        a,b=w(z);aq,bq=w(np.array([y+1j*h])); 
        G=.5*np.log1p(4*b*bq/((a-aq)**2+(b-bq)**2))
        ex=.5*np.log(abs(x*x+h*h)/(t*t+h*h))+.5*G
        r=ex*t*t/(h*eta); res.append((rho/K,f,r.max(),t[r.argmax()]/rho,eta[r.argmax()]/t[r.argmax()]))
for r in res: print('rho/side %.4f h/rho %.5f : sup %.3f at t/rho=%.3g, eta/t=%.3g'%r)
