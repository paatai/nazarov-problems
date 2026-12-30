# Curated by Paata Ivanisvili
# Paper audit 2 (centres-two-distances): Section 7.1, own maximization over alpha and psi (floating point, evidence only).
import numpy as np
from scipy.optimize import minimize
X,W=np.polynomial.legendre.leggauss(60)
def val(par,d,full=False):
    al=par[0]; co=np.array(par[1:])
    if not 0.02<al<1.5: return -1
    th=al*(X+1)/2; wt=al/2*W; u=th/al
    ps=sum(c*u**(2*k) for k,c in enumerate(co)); dps=sum(2*k*c*u**(2*k-1) for k,c in enumerate(co) if k)/al
    pa=sum(co)
    if ps.min()<.05 or ps.max()>1.55 or not .05<pa<1.55: return -1
    cz=np.cos(ps); k=1/np.tan(ps/2); dk=-dps/(2*np.sin(ps/2)**2)
    # sphere part: z in [-cos psi, cos psi]; element rho^{d-3} dz
    z=cz[:,None]*X[None,:]; wz=cz[:,None]*W[None,:]; r=np.sqrt(1-z*z)
    s0=(r**(d-3)*wz).sum(1); s1=(r**(d-2)*wz).sum(1)
    # cones: rho=(1-z)k, z in [cos psi,1], two of them
    q=np.sqrt(k**2*(1+k**2)+dk**2); y=1-cz
    c0=2*k**(d-3)*q*y**(d-1)/(d-1); c1=2*k**(d-2)*q*y**d/d
    sw=np.sin(th)**(d-3)*wt
    A=((s0+c0)*sw).sum(); M=((s1+c1)*np.cos(th)*sw).sum()
    ca=np.cos(pa); ka=1/np.tan(pa/2); za=ca*X; ra=np.sqrt(1-za*za); ya=1-ca
    f0=(ra**(d-2)*W).sum()*ca+2*ka**(d-2)*ya**(d-1)/(d-1); f1=(ra**(d-1)*W).sum()*ca+2*ka**(d-1)*ya**d/d
    sa=np.sin(al)**(d-3)
    A+=sa*f0/(d-2); M+=np.cos(al)*sa*f1/(d-1)
    return M/A
for d in (3,4,5,6):
    e0,a0={3:(.72,.51),4:(.82,.32),5:(.87,.23),6:(.90,.19)}[d]
    base=val([a0,np.arcsin(e0)],d); best=None
    for n in (1,2,3,4):
        x0=[a0,np.arcsin(e0)]+[0.]*(n-1) if best is None else list(best.x)+[0.]
        r=minimize(lambda p:-val(p,d),x0,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-9,fatol=1e-12))
        r=minimize(lambda p:-val(p,d),r.x,method='Nelder-Mead',options=dict(maxiter=20000,maxfev=20000,xatol=1e-9,fatol=1e-12)); best=r
        print(d,'terms',n,'value',round(-r.fun,6),'par',np.round(r.x,4))
    print(d,'wedge of Remark 4.1:',round(base,6))
