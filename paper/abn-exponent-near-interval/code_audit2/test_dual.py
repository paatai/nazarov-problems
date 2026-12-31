# Curated by Paata Ivanisvili
# Lemma 6.4: maximum over the path of u_{T_n}(zeta)-2 Im(zeta z)-u_K(z), compared with 2 e_+ y.
# No cancellation: u_{T_n}-u_K is the Poisson integral in the strip of the values on N,
# and u_K(zeta)-2 Im(zeta z)-u_K(z) = -2 Re( R sin^2((b-b_0)/2) ).
import numpy as np
from martin import Martin, gc
rng=np.random.default_rng(3)
def nodes(U):
    X=[];V=[]; x,w=gc(400)
    for a,b in U.E:
        if abs(.5*(a+b))<.5: continue
        t=.5*(a+b)+.5*(b-a)*x
        X.append(t); V.append(U.u(t)*np.sqrt((t-a)*(b-t))/np.sqrt(t*t-.25)*w)
    return np.concatenate(X),np.concatenate(V)
def diff(X,V,b):
    bp=np.arccosh(2*np.abs(X)); sg=np.where(X>0,1.,-1.); tot=0
    for s in (1,-1): tot=tot+np.sum(V*np.sin(b.real)/(np.cosh(b.imag-s*bp)-sg*np.cos(b.real)))/(2*np.pi)
    return tot
for r,Lam in ((1e-6,10),(1e-6,20),(1e-7,20),(1e-7,40),(1e-8,60)):
    rho=1/(4*Lam*np.sqrt(r)); M1,M2=.45*r,.3*r
    U=Martin([(-.5-.9*r,-.5-.9*r+M2),(-.5,.5),(.5+.05*r,.5+.05*r+M1),(.5+.7*r,.5+.7*r+.1*r)])
    X,V=nodes(U); ep=2/np.pi*np.sum(V[X>0]); out=[]
    for ang in (0,.8,-.8,1.3,-1.3):
        y=rho*np.cos(ang); x=rho*np.sin(ang); z=complex(x,-y); al=-np.angle(1j*z)
        R=np.sqrt(.25-z*z+0j); R=R if R.real>0 else -R
        b0=np.arcsin(.5/R+0j)
        if abs(R*np.cos(b0)-1j*z)>1e-9*rho: b0=np.pi-b0
        d=np.exp(1j*al/2); sl=b0.real*2*rho/d.real; A=min(16/(.9*np.cos(ang)),1.2*rho)
        S=np.concatenate([np.linspace(-sl*(1-1e-9),A,400),[0.],np.logspace(-9,-1,300),-np.logspace(-9,-1,300)]); S=S[(S>-sl)]
        f=lambda b: diff(X,V,b)-2*(R*np.sin((b-b0)/2)**2).real
        g=max(f(b0+s/(2*rho)*d) for s in S)
        bA=b0+A/(2*rho)*d
        g3=max(f(complex(bA.real,t)) for t in np.linspace(bA.imag,0,60))
        g4=max(f(complex(t,0)) for t in np.linspace(bA.real,np.pi-1e-6,400))
        out.append("%.3f"%(g/(2*ep*y))); assert g3<0 and g4<0
    print("r=%g Lambda=%d rho=%.1f: max/(2 e_+ y) for five directions:"%(r,Lam,rho)," ".join(out))
