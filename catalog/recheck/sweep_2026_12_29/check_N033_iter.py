# Curated by Paata Ivanisvili
# independent evaluation: value iteration F_{n+1}(a)=min_{b>=s}{2F_n(M(a,b))-Q(b)} on a grid, cubic interpolation of (Q-F)/(s-x)^5
import numpy as np
from scipy.special import erfc
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
s=3**.5; Q=lambda x:.5*erfc(x/2**.5)
g=np.linspace(1,s-1e-3,1500)
D=lambda x,F:(Q(x)-F)/(s-x)**5
f=lambda x:Q(x)
F=Q(g); 
def interp(F):
    d=D(g,F); cs=CubicSpline(g,d)
    def f(x):
        x=np.asarray(x,float); y=np.minimum(x,g[-1])
        return np.where(x>=s,Q(x),Q(x)-cs(y)*np.maximum(s-x,0)**5)
    return f
fn=lambda x:Q(x)
for n in range(12):
    G=np.empty_like(g)
    for i,a in enumerate(g):
        t=s-a
        obj=lambda b:float(2*fn(((a+b)/2)/np.sqrt(1+((b-a)/2)**2))-Q(b))
        r=minimize_scalar(obj,bounds=(s,a+3*t),method='bounded',options=dict(xatol=1e-9)); G[i]=r.fun
    F=G; fn=interp(F); print(n+1, 1/(2*F[0]))
phi=lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
lam=np.roots([8,0,0,0,-5,1]); lam=[r.real for r in lam if abs(r.imag)<1e-12 and .18<r.real<.22][0]
print('lambda',lam,'H*',(1-lam)**4*lam/(1-2*lam**5))
for i in (0,300,700,1000,1200,1300,1350): print(round(g[i],4),'(Q-F)/(phi(s)(s-a)^5) =',(Q(g[i])-F[i])/(phi(s)*(s-g[i])**5))
