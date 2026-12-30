# Curated by Paata Ivanisvili
# class K=conv([-e,e] u C), O(d-2)-symmetric; C bounded by the cone theta=alpha and a curve psi(theta). Maximize b.
import numpy as np, sys
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
from scipy.special import betainc, beta
def Sm(m,a):  # int_a^{pi/2} sin^m
    c=np.cos(a)**2
    return 0.5*beta(0.5,(m+1)/2)*betainc(0.5,(m+1)/2,c)
def MS(d,al,psi_c,ng=24):
    # psi(theta)= polynomial in theta^2 with Chebyshev-type coefficients
    gx,gw=leggauss(ng); th=al*(gx+1)/2; w=gw*al/2
    s=(th/al)**2
    pf=np.polynomial.polynomial.Polynomial(psi_c); psi=pf(s); dpsi=pf.deriv()(s)*2*th/al**2
    pa=pf(1.0)
    st=np.sin(th)**(d-3)
    rho=1/np.tan(psi/2); drho=-0.5/np.sin(psi/2)**2*dpsi; t=1-np.cos(psi)
    f=t**(d-1)/(d-1)*rho**(d-3)*np.sqrt(rho**2+rho**4+drho**2)
    S=(w*st*(Sm(d-2,psi)+f)).sum()
    M=(w*st*np.cos(th)*(Sm(d-1,psi)+f*(d-1)/d*np.sin(psi))).sum()
    # lateral face F+: polar coords from 0: triangle (0),(1,0),(cos pa, sin pa) and sector
    sp,cp=np.sin(pa),np.cos(pa); lat=np.sin(al)**(d-3)
    # int over triangle of r^{j}: region 0<r<sp, x from r*cp/sp to 1-r*(1-cp)/sp : width 1-r/sp
    tri=lambda j: sp**(j+1)/((j+1)*(j+2))
    sec=lambda j: Sm(j,pa)/(j+2)
    S+=lat*(tri(d-3)+sec(d-3)); M+=lat*np.cos(al)*(tri(d-2)+sec(d-2))
    return M,S
def solve(d,deg=4,x0=None):
    def f(p):
        al=p[0]
        if not(1e-4<al<1.5): return 1
        try: M,S=MS(d,al,p[1:])
        except Exception: return 1
        if not np.isfinite(M/S): return 1
        return -M/S
    best=None
    if x0 is None:
        starts=[[0.5,0.7]+[0]*(deg-1),[0.3,1.0]+[0]*(deg-1)] if d<6 else [[0.15,1.2]+[0]*(deg-1),[0.1,1.0]+[0]*(deg-1)]
    else: starts=[x0]
    for s0 in starts:
        r=minimize(f,s0,method='BFGS',options=dict(gtol=1e-11))
        r=minimize(f,r.x,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-15,maxiter=20000,maxfev=20000))
        r=minimize(f,r.x,method='BFGS',options=dict(gtol=1e-11))
        if best is None or r.fun<best.fun: best=r
    return best
if __name__=='__main__':
    for d in (3,4,5,6,8,10):
        for deg in (1,3,5):
            r=solve(d,deg); lam=-r.fun; al=r.x[0]; pf=np.polynomial.polynomial.Polynomial(r.x[1:])
            p0,pa=pf(0.0),pf(1.0)
            print(d,deg,'B=%.8f alpha=%.5f psi0=%.5f psi_al=%.5f  y_gamma(0)=%.4f y_gamma(al)=%.4f'%(lam,al,p0,pa,np.sin(p0),np.sin(pa)*np.cos(al)),flush=True)
