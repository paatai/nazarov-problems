# Curated by Paata Ivanisvili
# Floating-point checks near the wall: (9.10) with i=1 for small kappa, and the limits of b^2/(cD) for theta -> pi/6 (Section 1.4).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, importlib, contextlib, io
with contextlib.redirect_stdout(io.StringIO()): m=importlib.import_module('margin')
mn=9
for k in np.exp(np.linspace(np.log(1e-7),np.log(.02),60)):
    aa=np.concatenate([k*np.exp(np.linspace(np.log(1e-3),np.log(50),200)),np.linspace(1e-3,np.pi/3-k-1e-9,300)]); aa=aa[(aa>0)&(aa<np.pi/3-k)]
    A,B,mu=m.F(k); s,co=np.sin(aa),np.cos(aa); L=np.log1p(aa/k); T=aa-2*k*L+k*aa/(k+aa)
    J1=((s/k-L*co-(s-aa*co)/(k+aa)-s/2*T)/9+5/18*(1-co))/s**2; r=2*m.mu0*(A*np.sin(3*k+aa)-B*s)*np.sin(3*k)*J1/mu**2; mn=min(mn,(r.min()-1)/k)
print("(9.10), i=1, 60 values of kappa in [1e-7,0.02]: min of (LHS/RHS-1)/kappa = %.4f (must be > 0)"%mn)
from scipy.integrate import quad
def q(t,tp):
    k=np.pi/6-t; A,B,mu=m.F(k); al=tp-t; Nc=A*np.cos(3*t+al)+B*np.sin(al); J=quad(lambda s:np.sin(tp-s)*m.F(np.pi/6-s)[2]/np.cos(3*s)**2,t,tp,limit=400,points=[tp] if al>0 else None)[0]
    return np.sin(al)**2*mu**2/np.cos(3*t)/(2*Nc*J)
for k in (1e-2,1e-3,1e-4,1e-6):
    t=np.pi/6-k; print("kappa=%.0e: b^2/(cD): theta'=0: %.4f | alpha=+kappa/2: %.4f | alpha=-kappa: %.4f"%(k,q(t,0.0),q(t,t+k/2),q(t,t-k)))
