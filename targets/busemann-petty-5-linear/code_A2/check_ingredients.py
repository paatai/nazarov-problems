# Curated by Paata Ivanisvili
# Floating-point sanity check of the ingredients of constructor_A2.md for bodies of revolution in R^n (evidence only).
# K = { (x1,x') : |x'| <= f(x1) } given by the gauge ||(cos t, sin t)|| = N(cos t, sin t), N a norm on R^2 symmetric in both variables.
import numpy as np
from math import gamma,pi
def mean(n,th): # weights for the normalized measure of S^{n-1}, zonal functions of the polar angle th
    w=np.sin(th)**(n-2); return w/w.sum()
def norms():
    ang=[.35,.9,1.35]
    yield "polygonal", lambda x,y: np.max([x*np.cos(a)/d+y*np.sin(a)/d for a,d in ((0,1.1),(.6,.93),(1.1,.97),(pi/2,1.0))],axis=0)
    yield "ball with caps cut", lambda x,y: np.maximum(np.hypot(x,y),x/np.cos(.5))
    yield "l3-type", lambda x,y: ((x/1.05)**3+y**3)**(1/3)
def run(n,M=20000,L=60):
    th=(np.arange(M)+.5)*pi/2/M; w=mean(n,th); x,y=np.cos(th),np.sin(th); out=[]
    # Gegenbauer polynomials, normalized in L^2 of the sphere
    lam=(n-2)/2; C=[np.ones(M),2*lam*x]
    for k in range(2,L+2): C.append((2*(k+lam-1)*x*C[k-1]-(k+2*lam-2)*C[k-2])/k)
    Y={l:C[l]/np.sqrt((w*C[l]**2).sum()) for l in range(0,L+1,2)}
    nu={0:1.0}
    for l in range(2,L+1,2): j=l//2; nu[l]=-nu[l-2]*(2*j-1)/(n-3+2*j)
    for name,N in norms():
        rho=1/N(x,y); pts=np.c_[rho*x,rho*y]; h=np.array([(pts@np.array([a,b])).max() for a,b in zip(x[::10],y[::10])]); h=np.interp(th,th[::10],h); h=np.maximum(h,rho)
        dphi=np.gradient(np.log(rho),th); dpsi=np.gradient(np.log(h),th); D=1-rho/h
        s=dphi*dpsi; lhs=[(n-1)*(w*np.maximum(t-rho,0)/rho).sum()-(w*dphi**2*(rho<t)).sum() for t in np.quantile(rho,[.2,.4,.6,.8,.99])]
        p=rho**(n-1); p=p/(w*p).sum(); pl={l:(w*p*Y[l]).sum() for l in Y}; b=sum(nu[l]*pl[l]*Y[l] for l in Y)
        # direct computation of b=Rp at a few points: u at polar angle t0, v=cos(a) e' + sin(a) ..., <v,e> = sin(t0) cos(a)
        a=(np.arange(4000)+.5)*pi/4000; wa=np.sin(a)**(n-3); wa/=wa.sum(); chk=max(abs((wa*np.interp(np.arccos(np.abs(np.sin(t0)*np.cos(a))),th,p)).sum()-np.interp(t0,th,b)) for t0 in (.2,.7,1.2))
        db=np.gradient(b,th); dp=np.gradient(p,th); sp=sum(l*(l+n-2)*nu[l]*pl[l]**2 for l in Y)
        out.append((name,min((s-D)[5:-5]),min(lhs),max(lhs),chk,(w*db*dp).sum(),sp))
    return out
for n in (6,7):
    for name,a,l0,l1,chk,e1,e2 in run(n): print("n=%d %-20s min(s-D) %.1e | convexity (n-1)E(t-rho)_+/rho-E[y;rho<t]: min %.2e max %.2e | Rp series-direct %.1e | E<grad p,grad b> %.6f = %.6f"%(n,name,a,l0,l1,chk,e1,e2))
