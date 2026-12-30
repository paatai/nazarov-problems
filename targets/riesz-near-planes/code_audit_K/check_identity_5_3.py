# Curated by Paata Ivanisvili
# Numerical test of (3.5) and of the identity (5.3) of the text n045_EK for k=1, general V (no zero field is needed for (5.3)).
# U = -c1|y|^alpha + P[V], c0 = 2 alpha c1, c1 = 1, lambda = dx + mu', mu' = -B(x), P[V] = V + B y^alpha + O(y^2).
import numpy as np
from math import gamma, sqrt, pi
def run(al,z,r,V,dV):
    a=1-al; k=1; c1=1.0; c0=2*al*c1; cP=gamma((1+al)/2)/(sqrt(pi)*gamma(al/2))
    H=0.09; kk=np.arange(-48,49)*H; tx=0.5*(1+np.tanh(pi/2*np.sinh(kk))); tw=0.5*H*pi/2*np.cosh(kk)/np.cosh(pi/2*np.sinh(kk))**2
    m=(tx>1e-12)&(tx<1-1e-12); tx=tx[m]; tw=tw[m]                         # tanh-sinh nodes on (0,1)
    th=np.concatenate([tx*pi/2,-tx*pi/2]); wt=np.concatenate([tw,tw])*pi/2*cP*np.cos(np.concatenate([tx,tx])*pi/2)**(al-1); tan=np.tan(th)
    def PV(x,y): return np.tensordot(V(x[...,None]+y[...,None]*tan),wt,1)
    def grad(x,y):
        d=dV(x[...,None]+y[...,None]*tan); return np.tensordot(d,wt,1),np.tensordot(d*tan,wt,1)
    ph=np.concatenate([tx*pi/2,pi-tx*pi/2]); pw=np.concatenate([tw,tw])*pi/2           # upper half circle, factor 2 by symmetry
    def circ(rho,f): return 2*np.sum(pw*(rho*np.sin(ph))**a*f(z+rho*np.cos(ph),rho*np.sin(ph)))*rho
    Vz=V(np.array(z))
    def g2(x,y):
        gx,gy=grad(x,y); gy=gy-c1*al*y**(al-1); return gx**2+gy**2
    E=sum(w*r*circ(r*t,g2) for t,w in zip(tx,tw))
    Hh=circ(r,lambda x,y:(PV(x,y)-c1*y**al-Vz)**2); Ht=lambda q: circ(q,lambda x,y:(PV(x,y)-Vz)**2)
    W=r**(-k-al)*E-al*r**(-k-al-1)*Hh; e=1e-3*r
    d=((r+e)**(-k-1-al)*Ht(r+e)-(r-e)**(-k-1-al)*Ht(r-e))/(2*e)
    gl,gw=np.polynomial.legendre.leggauss(60); x=z+r*gl
    de=0.02; D2=lambda q:(V(q+2e-3)+V(q-2e-3)-2*V(q))/4e-6; D4=lambda q:(D2(q+4e-2)+D2(q-4e-2)-2*D2(q))/1.6e-3
    gt,gw2=np.polynomial.legendre.leggauss(80); seg=[de,.1,.5,1.5,4.,10.]
    t=np.concatenate([(b_+a_)/2+(b_-a_)/2*gt for a_,b_ in zip(seg[:-1],seg[1:])]); wt2=np.concatenate([(b_-a_)/2*gw2 for a_,b_ in zip(seg[:-1],seg[1:])])
    B=cP*np.array([np.sum(wt2*(V(xx+t)+V(xx-t)-2*V(np.array(xx)))*t**(-1-al))-2*V(np.array(xx))*10.**(-al)/al+D2(xx)*de**(2-al)/(2-al)+D4(xx)*de**(4-al)/(12*(4-al)) for xx in x])
    mass=np.sum(gw*r*(V(x)-Vz)*(2-B))
    return W,(r/2)*d+c0*r**(-k-al)*mass,(r/2)*d,c0*r**(-k-al)*mass
V=lambda x:0.8*np.exp(-x**2)+0.3*np.exp(-2*(x-1.3)**2); dV=lambda x:-1.6*x*np.exp(-x**2)-1.2*(x-1.3)*np.exp(-2*(x-1.3)**2)
for al,z,r in ((1.5,0.2,0.7),(1.5,-0.4,1.8),(1.25,0.6,1.1),(1.8,0.1,2.5)):
    W,R,p,q=run(al,z,r,V,dV); print(f"alpha={al} z={z} r={r}: W_alpha={W:.6f}  rhs of (5.3)={R:.6f}  diff={W-R:+.1e}  (derivative part {p:.4f}, mass part {q:.4f})")
