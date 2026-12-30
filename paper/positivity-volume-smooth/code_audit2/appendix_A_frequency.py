# Curated by Paata Ivanisvili
# Appendix A, (A.2) and the identity behind Step 3, Euclidean case, n = 3, centre z != 0:
# M' = 2 s V, T' = (M+1)/s, and sum (k-M)^2 |phi_k|^2 = s^2 V |phi|^2
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(5)
# random harmonic polynomial: sum of Re (a.x)^k with null vectors a in C^3
nv=[]
for k in range(0,9):
    for _ in range(3):
        u=rng.normal(size=3);u/=np.linalg.norm(u);v=rng.normal(size=3);v-=v @ u*u;v/=np.linalg.norm(v)
        nv.append((k,u+1j*v,rng.normal()*2.0**(-k*0.3)))
F=lambda x: sum(c*np.real((x @ a)**k) for k,a,c in nv)
G=lambda x: sum(c*np.real(k*(x @ a)[...,None]**max(k-1,0)*a) for k,a,c in nv if k>0)
t,w=leggauss(40);ph=np.arange(80)*2*np.pi/80
TH=np.array([[np.sqrt(1-a*a)*np.cos(p),np.sqrt(1-a*a)*np.sin(p),a] for a in t for p in ph]);WT=np.repeat(w,80)*2*np.pi/80
def q(z,s):
    x=z+s*TH;f=F(x);fn=np.sum(G(x)*TH,axis=1);H=s*s*(WT @ f**2);I=s*s*(WT @ (f*fn))
    M=s*I/H;V=s*s*(WT @ (fn-I/H*f)**2)/H
    return M,V,.5*np.log(H)
z=np.array([.3,-.2,.5])
for s in (.3,.7,1.1):
    e=1e-4;M,V,T=q(z,s);Mp=(q(z,s+e)[0]-q(z,s-e)[0])/(2*e);Tp=(q(z,s+e)[2]-q(z,s-e)[2])/(2*e)
    print('s',s,'M',round(M,4),' M\'-2sV',Mp-2*s*V,' T\'-(M+1)/s',Tp-(M+1)/s)
