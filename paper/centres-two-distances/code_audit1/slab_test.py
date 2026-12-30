# Curated by Paata Ivanisvili
# Paper audit 1: Proposition 2.4, (2.9), tested for conv(cap in the slab |x_v|<=W/2, -e) resp. conv(cap,0) in dimension d (quadrature).
import numpy as np
from scipy.special import gamma
from scipy.optimize import brentq
gx,gw=np.polynomial.legendre.leggauss(400); 
q=lambda m: gamma(m/2)/(np.sqrt(np.pi)*gamma((m-1)/2))
def quad(f,a,b): return (b-a)/2*(gw*f((b-a)/2*gx+(a+b)/2)).sum()
def cst(m):
    mu=lambda a,b: q(m)*quad(lambda t:np.sin(t)**(m-2),a,b)
    dE=lambda a: np.cos(a/2)**m-np.sin(a)*quad(lambda t:np.sin(t)**(m-2),a,(np.pi+a)/2); a=brentq(dE,.3,1.2); b=(np.pi+a)/2
    dE1=lambda a: np.cos(a)**(m-1)-np.sin(a)*quad(lambda t:np.sin(t)**(m-2),a,a+np.pi/2); a1=min(brentq(dE1,.1,1.2),np.pi/6)
    C=q(m)*np.sin(a)**(m-1)/(m-1); C1=q(m)*np.sin(a1)**(m-1)/(m-1)
    return 1+C+np.cos(a)*mu(a,b)-mu(b,np.pi),a,C+mu(a,b),C1+np.cos(a1)*mu(a1,a1+np.pi/2),a1
for d in (8,9,12):
    m=d-1; E,a,F,E1,a1=cst(m); gam=2*q(d)/(d-1); tv=np.sin(np.pi/2*gx); wv=gw*np.pi/2*np.cos(np.pi/2*gx)*q(d)*(1-tv**2)**((d-3)/2); th=(gx+1)*np.pi/2; wt=gw*np.pi/2*q(m)*np.sin(th)**(m-2)
    for W in (.02,.1,.3,.6):
        out=[]
        for al,which in ((a,0),(a1,1),(a*.9,0),(a*1.1,0)):
            c=np.cos(al); yv=np.linspace(0,min(W/2,np.sqrt(1-c*c)),400); rho=np.sqrt(1-yv**2)[:,None]; ct,st=np.cos(th)[None,:],np.sin(th)[None,:]
            cap=np.where(rho*ct>=c,rho,ct*c+st*np.sqrt(np.maximum(rho**2-c*c,0)))                                       # support function of the cap with |y'|<=rho
            s=0
            for t,w in zip(tv,wv):
                r=np.sqrt(1-t*t); h=(abs(t)*yv[:,None]+r*cap).max(0); h=np.maximum(h,-r*np.cos(th) if which==0 else 0); s+=w*(wt*h*r*np.cos(th)).sum()
            out.append(d*s)
        print('d=%d W=%.2f: (2.9) circumradius: s=%.5f (other alpha %.5f, %.5f) <= %.5f ; diameter: s=%.5f <= %.5f'%(d,W,out[0],out[2],out[3],E-1+gam*W*F/2,out[1],E1*(1+gam*W/2)))
