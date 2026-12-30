# Curated by Paata Ivanisvili
# (1) averaged kernel in Lemma 5.1; (2) |D^2 phi| <= phi; (3) algebra of (5.3)-(5.6); (4) solid angle in Lemma 5.1 (ii)
import numpy as np
from math import gamma,pi
rng=np.random.default_rng(0)
def om(d): return 2*pi**(d/2)/gamma(d/2)
for d in (3,4,6):
    for eps in (0.05,0.5):
        s=d-1-eps; c,w=np.polynomial.legendre.leggauss(4000)      # c = cos angle, weight (1-c^2)^((d-3)/2)
        W=w*(1-c*c)**((d-3)/2); W/=W.sum(); worst=0; mn=9; tay=0
        for v in np.concatenate([np.linspace(0.02,0.95,25),np.linspace(1.05,12,60)]):   # rho = 1
            a=v+c; r2=v*v+2*v*c+1; Kbar=(W*a*r2**(-(s+1)/2)).sum()
            worst=max(worst,Kbar*v**s); mn=min(mn,Kbar*v**s)
            if v>=2: tay=max(tay,abs(Kbar-v**(-s))*v**(s+2))
        print('d',d,'eps',eps,'Kbar |v|^s in [%.4f, %.4f], Taylor constant %.3f'%(mn,worst,tay))
k=5; m=0
for _ in range(20000):
    y=rng.standard_normal(k)*rng.exponential(2); psi=np.sqrt(1+y @ y); g=-y/psi; H=np.outer(g,g)-(np.eye(k)/psi-np.outer(y,y)/psi**3)
    m=max(m,np.abs(np.linalg.eigvalsh(H)).max())
print('max |D^2 phi|/phi =',round(m,5))
err=0
for _ in range(2000):
    d=5; F=rng.standard_normal(d); F*=rng.random()/np.linalg.norm(F); e=np.zeros(d); e[-1]=1
    Fe=F[-1]; Fp=F.copy(); Fp[-1]=0; r=(1-F @ F)/2; g=r+Fp @ Fp; mm=Fe*Fp; P=np.eye(d)-np.outer(e,e); N=np.outer(Fp,Fp)+r*P
    err=max(err,np.abs(np.outer(F,F)-(F @ F)/2*np.eye(d)-(np.outer(e,e)-np.eye(d)/2-g*np.outer(e,e)+np.outer(e,mm)+np.outer(mm,e)+N)).max())
    q=1-abs(Fe); assert q/2-1e-12<=g<=2*q+1e-12 and mm @ mm<=g+1e-12 and g<=1-Fe**2+1e-12<=2*g+2e-12 and 0<=g<=1
print('decomposition error %.1e, inequalities for g, m, q hold'%err)
for d in (3,4,7):
    t=np.linspace(0,pi/2,200001)[1:-1]; f=np.tan(t)**(d-2)/np.cos(t)**2/(np.tan(t)**2+1)**(d/2); print('d',d,'solid angle/omega_d = %.6f'%(om(d-1)*np.trapezoid(f,t)/om(d)))
