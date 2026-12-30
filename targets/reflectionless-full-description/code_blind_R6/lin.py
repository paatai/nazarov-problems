# Curated by Paata Ivanisvili
"""d=2, s=1+beta. Check of the linearization at the equally spaced lines: layer j: y=j+(-1)^j a cos(kx), density 1.
Q_A(r)=c1 r^(1+beta)+sum_{i!=0}[kappa'(i)-(-1)^i d_t^2 q(r,i)], and of the single light layer symbol c1 r^(1+beta)."""
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma
from scipy.optimize import brentq
def setup(beta):
    s=1+beta; n=1; cp=np.pi**(n/2)/(2*gamma((s+1)/2))
    c0=quad(lambda z:(1+z*z)**(-(s+1)/2),-np.inf,np.inf)[0]
    c1=2*(quad(lambda z:(1-np.cos(z))*z**(-s-1),0,1)[0]+1/s-quad(lambda z:z**(-s-1),1,np.inf,weight='cos',wvar=1)[0])
    def qtt(r,t):   # d_t^2 q
        f=lambda v:(lambda lam:lam*lam**(-(3-beta)/2)*(-2*lam+4*lam*lam*t*t)*np.exp(-lam*t*t-r*r/(4*lam)))(np.exp(v)); return -cp*quad(f,-40,40,limit=400,points=[np.log(r/(2*abs(t)))])[0]
    kp=lambda t:-beta*c0*abs(t)**(-1-beta)
    zeta=sum(i**(-1-beta) for i in range(1,200001))+ (200000.5)**(-beta)/beta
    def QA(r): return c1*r**(1+beta)-2*beta*c0*zeta-2*sum((-1)**i*qtt(r,i) for i in range(1,int(40/r)+3))
    return s,c0,c1,qtt,QA
def field(beta,k,a,x,J=400):
    s=1+beta; P=2*np.pi/k; h=lambda u:a*np.cos(k*u); tot=0
    # own layer, symmetrized
    g=lambda z:((h(x)-h(x-z))*(z*z+(h(x)-h(x-z))**2)**(-(s+1)/2)+(h(x)-h(x+z))*(z*z+(h(x)-h(x+z))**2)**(-(s+1)/2))
    tot+=quad(g,1e-9,P,limit=300)[0]; 
    N=4000
    for m in range(1,60): tot+=quad(g,m*P,(m+1)*P,limit=100)[0]
    tot+=2*h(x)*(60*P)**(-s)/s
    u=(np.arange(N)+.5)/N*P
    for i in range(1,J+1):
        for sg in(1,-1):
            jj=sg*i; hi=(-1)**i*h(u); t=h(x)-jj-hi
            # sum over periods with Euler-Maclaurin tail
            v=0; L=30+3*i
            for m in range(-(L//int(np.ceil(P))+2),(L//int(np.ceil(P))+2)+1):
                d=x-u-m*P; v+=(t*(d*d+t*t)**(-(s+1)/2)).sum()*P/N
            Z=((L//int(np.ceil(P))+2)+.5)*P; v+=2*np.mean(t)*(Z**(-s)/s); tot+=v
    return tot
for beta in(.5,):
    s,c0,c1,qtt,QA=setup(beta); ks=brentq(QA,.3,20); print("beta",beta,"c1",c1,"k_*=",ks,"QA(1),QA(ks/2),QA(2ks):",QA(1.),QA(ks/2),QA(2*ks))
    for k in(2.0,ks,5.0):
        a=1e-3; print("k=%.4f field at x=0 / a: %.4f   Q_A(k)=%.4f"%(k,(field(beta,k,a,0.0,J=60)-field(beta,k,-a,0.0,J=60))/(2*a),QA(k)))
