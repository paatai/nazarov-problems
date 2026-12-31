# Curated by Paata Ivanisvili
# check: -log|z0-2 pi i l| = sum_i pi_s(i) kappa(i-l), kappa(0)=0, kappa(m)=-log(2 pi|m|);  sum_j rho(j) kappa(j-l) - kappa(l) = -delta_{l0}/Lambda
import numpy as np
from scipy.special import digamma
n=400000
x=np.arange(1,n)/n
Phi=-np.euler_gamma-(digamma(x)+digamma(1-x))/2
J=np.arange(-n//2,n//2)
kap=np.zeros(n); nz=J!=0; kap[nz]=-np.log(2*np.pi*np.abs(J[nz]))
def conv(p,l):   # sum_i p(i) kappa(i-l), p indexed by J
    m=J-l; k=np.zeros(n); q=m!=0; k[q]=-np.log(2*np.pi*np.abs(m[q])); return np.sum(p*k)
for s in (2.0,5.0,20.0):
    Ps=np.zeros(n-1)
    for i in range(int(60/s)+3): Ps+=np.exp(-s*(i+x))/(i+x)+np.exp(-s*(i+1-x))/(i+1-x)
    r=np.concatenate([[1],Ps/2/Phi]); p=np.fft.fft(r).real/n; p=np.roll(p,n//2)
    # tail correction for |i|>n/2 : pi(i)~ s/(2 pi^2 i^2)
    tail=2*s/(2*np.pi**2)*(-(np.log(2*np.pi*n/2)+1)/(n/2))
    print("s",s,"mass",p.sum(),[ (round(conv(p,l)+0*tail,6),round(-0.5*np.log(s*s+(2*np.pi*l)**2),6)) for l in (0,1,2,5)],"pi(0..3)",np.round(p[n//2:n//2+4],5))
f=np.concatenate([[0],1/Phi]); F=np.fft.fft(f).real/n; Lam=F[0]; rho=-F/Lam; rho[0]=0; rho=np.roll(rho,n//2)
print("Lambda",Lam,"1/Lambda",1/Lam,"mass",rho.sum(),[round(conv(rho,l)-(0 if l==0 else -np.log(2*np.pi*l)),6) for l in (0,1,2,3,10)])
