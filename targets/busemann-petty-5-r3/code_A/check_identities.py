# Curated by Paata Ivanisvili
# NOTE.md, Section 2: (a) smooth body of revolution, h=1+sum c_k P_k: identities (2) and (3); (b) polytopes: inequality (3) and the family of identities of SKETCH.md, item 1.
import numpy as np
from numpy.polynomial import legendre as Lg
x,w=Lg.leggauss(400); s=np.sqrt(1-x*x); w=w/2
def ev(c,f): 
    v=np.zeros(max(c)+1); 
    for k,a in c.items(): v[k]=a
    return Lg.legval(x,v),Lg.legval(x,Lg.legder(v)),Lg.legval(x,Lg.legder(v,2))
for c in ({4:.03,6:-.012},{2:.1,4:-.02,8:.003},{6:-.018,10:.001}):
    h,h1,h2=ev(c,0); h=1+h; ht=-s*h1; htt=s*s*h2-x*h1            # derivatives in the polar angle
    r1=h+htt; r2=h-x*h1; assert min(r1.min(),r2.min())>0
    X=h*s+ht*x; Z=h*x-ht*s; rho=np.hypot(X,Z); m=w*h*r1*r2/rho**3  # m = d sigma_w transported to normals
    p=ht/h; t2=p*p; sec=np.sqrt(1+t2); dn=htt/h-p*p                # d_n t = psi'' (meridian direction)
    print('mass %.9f | E_w t^2 = %.9f, formula (3) %.9f | E log h - E log rho = %.9f, formula (2) %.9f'%(m.sum(),m@t2,w@(2*(sec-1)-2*t2/sec*dn),w@np.log(h)-m@np.log(rho),w@((sec-1)-(1-1/sec)*dn)))
from lab import *
from t1 import bodies
rng=np.random.default_rng(3)
n_,m_=200,400; y,wy=Lg.leggauss(n_); q=2*np.pi*(np.arange(m_)+.5)/m_; Yg,Pg=np.meshgrid(y,q,indexing='ij'); sg=np.sqrt(1-Yg**2)
W=np.stack([sg*np.cos(Pg),sg*np.sin(Pg),Yg],-1).reshape(-1,3); wt=np.repeat(wy/2/m_,m_); O,_=np.linalg.qr(rng.normal(size=(3,3))); W=W@O.T
B=bodies()
for name in ('cube','octa','dodeca(12)','ball-12caps28','randpoly6.0','randhull8.0','randpoly20.1'):
    K=B[name]; K=Body(K.N,K.c/np.max(np.linalg.norm(K.V,axis=1))); r,n=K.rad(W); hw=r*np.sum(n*W,1); h,xx=K.sup(W); rx=np.linalg.norm(xx,axis=1); out=[]
    for S in (-1.,-.05,1.5,6.):
        F=(r**3/hw)*np.abs(S-r*r)**-1.5*np.abs(S-hw*hw)**-.5*(2+3*(r*r-hw*hw)/(S-r*r)); G=np.abs(S-rx**2)**-.5*np.abs(S-h*h)**-1.5*(2*h*h-(rx**2-h*h)*(S+2*h*h)/(S-h*h)); out.append('%.5f=%.5f'%(wt@F,wt@G))
    tw=(r/hw)**2-1; tu=(rx/h)**2-1; sc=np.sqrt(1+tu); print(name,' '.join(out),'| E_w t^2 = %.4f <= %.4f'%(wt@tw,2*(wt@((sc-1)+tu*sc))))
