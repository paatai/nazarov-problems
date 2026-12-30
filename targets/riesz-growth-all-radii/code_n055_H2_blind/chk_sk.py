# Curated by Paata Ivanisvili
# Check of the identity of Lemma 4.2 for s = k (k = 2, 3): J_kappa(f) >= pi*gamma_tau*Gagliardo form, ratio -> 1 for kappa -> 1.
import numpy as np
from math import gamma, pi
rng=np.random.default_rng(1)
def ft_const(a,k):            # FT of |x|^{-a} is ft_const*|xi|^{a-k}
    return pi**(k/2)*2**(k-a)*gamma((k-a)/2)/gamma(a/2)
def run(k,n,L,kap,nf):
    s=k; sp=s+kap; tau=kap/2
    x=(np.arange(n)-n/2)*(L/n); h=(L/n)**k
    X=np.meshgrid(*([x]*k),indexing='ij')
    fr=2*pi*np.fft.fftfreq(n,L/n); Xi=np.meshgrid(*([fr]*k),indexing='ij')
    q=np.sqrt(sum(z*z for z in Xi)); q0=q.copy(); q0[(0,)*k]=1.0
    m1=ft_const(s-1,k)*q0**(s-1-k)/(1-s); m2=ft_const(sp-1,k)*q0**(sp-1-k)/(1-sp)
    m1[(0,)*k]=0; m2[(0,)*k]=0
    c=pi**(k/2)*gamma((k+1-sp)/2)/gamma((sp-1)/2)/(2*pi*(sp-1))
    k0=gamma(k/2+tau)*gamma(-0.5)/(gamma(-tau)*gamma((k+1)/2))
    g=c*tau*k0
    A=pi**(k/2)*abs(gamma(-tau))/(4**tau*gamma(k/2+tau))
    out=[]
    for _ in range(nf):
        f=np.zeros([n]*k)
        for _ in range(rng.integers(1,8)):
            cen=rng.uniform(-1.2,1.2,k); w=rng.uniform(0.12 if k==2 else 0.35,0.6,k)
            f+=rng.uniform(0.2,1)*np.exp(-sum(((X[i]-cen[i])/w[i])**2 for i in range(k)))
        F=np.fft.fftn(f); J=0
        for i in range(k):
            V=np.real(np.fft.ifftn(1j*Xi[i]*m1*F)); W=np.real(np.fft.ifftn(1j*Xi[i]*m2*F))
            J+=np.sum(f*V*W)*h
        lap=np.real(np.fft.ifftn(q**(2*tau)*F))
        gag=2*A*np.sum(f*f*lap)*h
        out.append(J/(pi*g*gag))
    return min(out),max(out)
for k,n,L in [(2,512,24.0),(3,128,14.0)]:
    for kap in [0.05,0.2,0.5,0.8,0.95,0.99]:
        lo,hi=run(k,n,L,kap,12 if k==2 else 5)
        print("k=s=%d kappa=%.2f  J/(pi*gamma*Gagliardo): min %.4f max %.4f"%(k,kap,lo,hi))
