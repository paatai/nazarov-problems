# Curated by Paata Ivanisvili
# Audit of constructor_A4.md, 3.3-3.6 (own code, evidence only). d=4, W'(r) = r^{-s-k1}(1+r^2)^{-(k2-k1)/2}, A=d-s-theta in (k1/2,k2/2).
# Left side: t(w,w) computed in the original variables. With z=y-u the function of 3.2(b) is t(w,w) = 2 int H(|z|) cos(w.z) dz,
#   H(|z|) = (1/2) int W'(|u|) [K_s(z+u)-K_s(z)].u/|u| |z^u|^{-theta} du,  no reduction to one dimension and no distributions.
# Right side: 4 c_A lam^{-A} s(lam) from (3.6), s(lam) = int_0^oo phi(b) sin(lam b) db, phi through G_0 as in 3.6.
import numpy as np
from math import gamma, pi, sin
from scipy.special import j1, roots_jacobi
from scipy.interpolate import CubicSpline
d=4; S1,S2,S3=2*pi,4*pi,2*pi**2
def run(s,k1,k2,A):
    th=d-s-A; Wp=lambda r:r**(-s-k1)*(1+r*r)**(-(k2-k1)/2)
    # I(q) = int_{-1}^1 (c+q)(1+2qc+q^2)^{-(s+1)/2} (1-c^2)^{(1-th)/2} dc ; tanh-sinh in the angle
    x=np.arange(-4.5,4.5,.02); E=np.exp(-pi*np.sinh(x)); a=pi/(1+E); a2=pi*E/(1+E); w=.02*pi*pi*np.cosh(x)*E/(1+E)**2; sa=np.sin(np.minimum(a,a2)); wt=w*sa**(2-th)
    h=.05; X=np.arange(h/2,np.arcsinh(45/1e-7),h); lq=1e-7*np.sinh(X); wq=1e-7*np.cosh(X)*h; lq=np.r_[-lq[::-1],lq]; wq=np.r_[wq[::-1],wq]   # graded at q=1, where I(q) ~ |q-1|^{3-th-s}
    ch=np.where(a<1.5,np.cos(a/2),np.sin(a2/2))**2; I=np.empty_like(lq)
    for i,l in enumerate(lq):
        m=np.expm1(l); q=1+m; u2=m*m+4*q*ch; I[i]=((m+2*ch)*u2**(-(s+1)/2)*wt).sum()      # 1+2qc+q^2 and c+q, c=cos a
    k0=np.argmin(abs(lq+12)); small=lq<lq[k0]; I[small]=I[k0]*np.exp(lq[small]-lq[k0])      # I(q)=Cq for small q (cancellation)
    lr=np.arange(-45,14,.05); H=np.empty_like(lr); q=np.exp(lq)
    for i,l in enumerate(lr): R=np.exp(l); H[i]=.5*S2*R**(-2*th-s+d)*(Wp(R*q)*q**(d-th)*I*wq).sum()
    p0,p1=d-2*th-2*s-k1,-th-s-1; env=lambda R: R**p0*(1+R)**(p1-p0); sp=CubicSpline(lr,H/env(np.exp(lr)))
    # phi and s(lam)
    cc=np.linspace(0,1,801)[1:]; cc=.5*(1-np.cos(pi*cc)); G=np.empty_like(cc); al=a
    for i,c in enumerate(cc):
        p=c*np.cos(al); b=np.sqrt(max(1-c*c,0))*np.sin(al)
        num=np.maximum(p+b,0)**(1-A)-np.maximum(p-b,0)**(1-A); inner=np.where(b>1e-9,num/np.where(b>1e-9,b,1)/(1-A),2*np.maximum(p,1e-300)**(-A)*(p>0))
        G[i]=S1*(w*sa**(2-th)*np.cos(al)*inner).sum()
    L=CubicSpline(np.r_[0,cc],np.r_[0,S2*G*np.sqrt(np.maximum(1-cc**2,0))]); cg=np.polynomial.legendre.leggauss(4000); X=.5*(cg[0]+1); LX=L(X)*cg[1]*.5
    def ell(v): return (LX*np.sin(v*X)).sum()
    def slam(lam):
        lp=np.arange(-60,np.log(1500/lam),.02); r=np.exp(lp); v=np.array([ell(lam*x_) if lam*x_>1e-6 else lam*x_*(LX*X).sum() for x_ in r])
        return (Wp(r)*r**(d-th)*v).sum()*.02
    cA=gamma(A)*sin(pi*A/2); out=[]
    for lam in (.5,1.,2.):
        # direct: 2|S^3| int H(R) R^3 (2 J_1(lam R)/(lam R)) dR ; smooth cut-off of the oscillating tail by averaging in the end point
        f=lambda R: sp(np.log(R))*env(R)*R**3*np.where(lam*R>1e-6,2*j1(lam*R)/(lam*R),1)
        l0=np.arange(-44,np.log(1/lam),.002); r0=np.exp(l0); part=(f(r0)*r0).sum()*.002
        R=np.linspace(np.exp(l0[-1]+.001),4000/lam,4000001); h=R[1]-R[0]; ff=f(R); cs=np.cumsum(ff)*h-.5*h*ff-.5*h*ff[0]; part+=cs[-200000:].mean()
        lhs=2*S3*part; rhs=4*cA*lam**(-A)*slam(lam); out.append((lam,lhs,rhs))
    s1,s2,s4=[o[2]*o[0]**A/(4*cA) for o in out]
    det=lambda l,sa_,sb: (4*cA*l**-A*sa_)*(4*cA*(2*l)**-A*sb)-(2*cA*(l**-A*sb+(2*l)**-A*sa_))**2
    print("s=%.2f k1=%.2f k2=%.2f A=%.3f theta=%.3f"%(s,k1,k2,A,th)); [print("   lam=%.1f  t(w,w) direct %.6f   4c_A lam^-A s(lam) %.6f   rel. diff. %.1e"%(o+(o[1]/o[2]-1,))) for o in out]
    print("   x(1,1)x(2,2)-x(1,2)^2 = %.4f,  x(.5,.5)x(1,1)-x(.5,1)^2 = %.4f  (must be >= 0 for a non-negative form)"%(det(1.,s2,s4),det(.5,s1,s2)),flush=True)
run(1.4,.9,1.7,.65); run(1.4,.4,1.9,.55); run(1.7,.3,2.,.4)
