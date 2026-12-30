# Curated by Paata Ivanisvili
import numpy as np
from scipy.integrate import quad, dblquad
rng=np.random.default_rng(3)
def K(v,s): return v/np.linalg.norm(v)**(s+1)
def menger(x,y,s):      # sum over the three vertices of K.K for the triple (0,x,y)
    return K(x-y,s) @ K(x,s)+K(y-x,s) @ K(y,s)+K(-x,s) @ K(-y,s)
def area_int(x,y,s):    # int over the ideal triangle (0,1,oo) of Laplace_H N^{-s} dA, N=|ux-y|^2/v+v|x|^2
    G=(x @ x)*(y @ y)-(x @ y)**2
    def f(v,u):
        N=((u*x-y) @ (u*x-y))/v+v*(x @ x)
        return (s*(s-1)*N**(-s)-4*s*(s+1)*G*N**(-s-2))/v**2
    return dblquad(f,0,1,lambda u:np.sqrt(max(u*(1-u),0)),lambda u:np.inf,epsabs=1e-7,epsrel=1e-7)[0]
for s in (1.0,1.5,2.5):
    c=quad(lambda t:(1/t+t)**(-s-1)/t,0,np.inf)[0]
    for _ in range(3):
        x,y=rng.normal(size=(2,3)); m=menger(x,y,s); a=area_int(x,y,s)
        print("s=%.1f  sum K.K = %.6f   -(1/(2 s c)) * area integral = %.6f"%(s,m,-a/(2*s*c)))
