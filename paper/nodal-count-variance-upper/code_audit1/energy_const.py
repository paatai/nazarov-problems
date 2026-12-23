# variance of int_{R Omega}(g^2-1) = 2 iint J_0(|x-y|)^2, square [-1,1]^2 and unit disc
import numpy as np
from scipy.special import j0
k0=(1-np.sqrt(2))/3+np.log(1+np.sqrt(2))
def square(N,h=0.1):
    t=(np.arange(int(2*N/h))+0.5)*h
    a=2*N-t
    s=0.0
    for i in range(0,len(t),500):
        r=np.sqrt(t[i:i+500,None]**2+t[None,:]**2)
        s+=np.sum(j0(r)**2*a[i:i+500,None]*a[None,:])
    return 2*4*s*h*h
def disc(R,h=0.005):
    d=(np.arange(int(2*R/h))+0.5)*h
    lens=2*R*R*np.arccos(d/(2*R))-0.5*d*np.sqrt(4*R*R-d*d)
    return 2*np.sum(j0(d)**2*lens*2*np.pi*d)*h
I_sq=8*4*k0/(2*np.pi)
print("4 I(square [-1,1]^2)=%.4f   4 I(disc)=%.4f"%(4*I_sq,32/3))
for N in (20,40,80,160): print("square N=%d  Var/N^3=%.4f"%(N,square(N)/N**3))
for R in (20,80,320,1280): print("disc R=%d  Var/R^3=%.4f"%(R,disc(R)/R**3))
