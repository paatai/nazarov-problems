# Curated by Paata Ivanisvili
# Theorem G on the Gaussian line, tested with Cortooms' tail functions F = F_0-e^{-beta x^2/2}P (n = 1): ratio must be >= 2/p.
import numpy as np
from scipy.optimize import minimize_scalar
def ratio(p,d,X):
    # U F in L^p(dx), U = e^{-x^2/(2p)}; G = U F_0 = e^{-(x-X)^2/(2p)}; UF = G - projection onto psi_0..psi_{d-1}
    sg=p/(2*(p-1)); be=1-2/p; L=X+12*np.sqrt(p)+3*np.sqrt(sg*4*d); x=np.linspace(-L,L,60001); h=x[1]-x[0]
    G=np.exp(-(x-X)**2/(2*p)); y=x/np.sqrt(sg)
    a=(2*np.pi*sg)**-.25*np.exp(-x*x/(4*sg)); b=y*a; C=np.zeros_like(x); C1=np.zeros_like(x); C2=np.zeros_like(x)
    prev=None
    psi=[a,b]
    for j in range(d+3):
        if j>=2: psi.append((y*psi[j-1]-np.sqrt(j-1)*psi[j-2])/np.sqrt(j))
    for j in range(d):
        c=(G*psi[j]).sum()*h; C+=c*psi[j]
        # U N U^{-1} = -d^2+beta x d+(p-1)x^2/p^2-1/p applied with psi' = (sqrt j psi_{j-1}-sqrt(j+1) psi_{j+1})/(2 sqrt sg)
        dp=lambda k: ((np.sqrt(k)*psi[k-1] if k>0 else 0)-np.sqrt(k+1)*psi[k+1])/(2*np.sqrt(sg))
        d1=dp(j); d2=((np.sqrt(j)*dp(j-1) if j>0 else 0)-np.sqrt(j+1)*dp(j+1))/(2*np.sqrt(sg))
        C1+=c*(-d2+be*x*d1+((p-1)*x*x/p**2-1/p)*psi[j])
    t=(x-X)/p; NG=-(t*t-1/p)*G-be*x*t*G+((p-1)*x*x/p**2-1/p)*G
    F=G-C; NF=NG-C1; w=np.abs(F)**(p-2)*F
    return (w*NF).sum()/((np.abs(F)**p).sum()*d)
print('p, 2/p, then (d, min over X of ratio)')
for p in (2.5,3.,4.,6.,10.):
    out=[]
    for d in (1,2,5,20,80,200):
        X0=np.sqrt(2*p/(p-1)*d); r=minimize_scalar(lambda t: ratio(p,d,t*X0),bounds=(.3,2.5),method='bounded',options={'xatol':1e-3}); out.append((d,round(float(r.fun),4)))
    print(p,round(2/p,4),out)
