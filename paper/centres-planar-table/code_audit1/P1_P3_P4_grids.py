# Curated by Paata Ivanisvili
# paper audit 1, N121: (P1), (P3), (P4) on grids in floating point, from the formulas printed in the paper
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
G=0.25495834715; pi=np.pi; A=lambda c:np.arctanh(np.sin(c))
k_=lambda c:(pi-c-np.sin(c))/(A(c)+np.tan(c)); t_=lambda c:(np.sin(c)+k_(c)*A(c))/pi
def chik(x,k): return x if k==0 else brentq(lambda c:c+k*np.tan(c)-x,0,pi/2-1e-13)
def Uk(t,k):                       # by integration of F_k, not by the closed form
    def F(x): c=chik(x,k); return k/np.cos(c)-np.cos(c)
    return quad(F,0,pi*(1-t),limit=200)[0]/pi
ell=lambda q,k:q/np.sin(q)-(1-k)/(1+np.cos(q))
def rhs(t,k,q):
    S=np.sin(chik(pi*(1-t),k)); s=np.sin(q); P=pi*t/2/S
    if s>S: return 9,0
    b=min(1,P*(S/s-1)/G); return Uk(t,k)+(1-k)*t-G*((1-b)/pi+b*t)+t*s*s*max(ell(q,k)-P,0),b
r=[(rhs(.372,1-(pi/2-q)*np.tan(q),q),q) for q in np.linspace(.746,1.5607,300)]; print("P3 max of the right side",max(r))
k2=k_(1.2); r=[(rhs(t,k2,.746),t) for t in np.linspace(.372,t_(1.2),200)]; print("P4 max",max(r))
def qmin(k): return 0. if k>=1 else brentq(lambda q:(pi/2-q)*np.tan(q)-1+k,0,1.5)
m=[]
for c in np.linspace(.7,1.2,501):
    k,t=k_(c),t_(c); q=qmin(k)+1e-9; S=np.sin(c); P=pi*t/2/S; m.append((min(c-q,P-ell(q,k),P*(S-np.sin(q))-G*np.sin(q)),c))
print("P1 smallest margin",min(m))
