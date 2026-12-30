# Curated by Paata Ivanisvili
# check of the multiplier formula Lhat_l(xi) = int_0^inf P_l(t,1) t^{-1+b-i xi} dt/t, b = kappa/2 < 0 (vectorised quadrature)
import numpy as np
from scipy.special import gamma, gegenbauer, loggamma
xg,wg=np.polynomial.legendre.leggauss(40)
def panels(e):
    e=np.asarray(e); h=np.diff(e)/2; m=(e[1:]+e[:-1])/2
    return (m[:,None]+h[:,None]*xg).ravel(),(h[:,None]*wg).ravel()
th,wt=panels(np.concatenate([[0],np.geomspace(1e-7,np.pi,60)]))
def C(l,d,u):
    if d==2: return np.cos(l*np.arccos(u))
    a=(d-2)/2; return gegenbauer(l,a)(u)/gegenbauer(l,a)(1.0)
def test(d,s,b,l,xi):
    sp=s+2*b; S2=2*np.pi**((d-1)/2)/gamma((d-1)/2); u=np.cos(th); W=wt*np.sin(th)**(d-2)*C(l,d,u)*S2
    X=50/abs(b) if l==1 else 60
    x,wx=panels(np.concatenate([-np.geomspace(18,1e-7,60),[0],np.geomspace(1e-7,X,90)])); t=np.exp(x)
    tot=0
    for i in range(0,len(x),400):
        T=t[i:i+400,None]; big=T>1e6
        q=2*(1-u)*T+(1-T)**2            # |t w - w'|^2 = (1-t)^2+2t(1-cos)
        h=q**((1-sp)/2)/(1-sp)
        lin=T*u-1/(1-sp)
        small=T<1e-3                    # Taylor (second order) to avoid cancellation
        v=h+lin if l<2 else h
        if l<2:
            a=(1-sp)/2; w=T*T-2*T*u; tay=(a*(a-1)/2*w*w+a*(a-1)*(a-2)/6*w**3+a*T*T)/(1-sp)
            v=np.where(small,tay,v)
        tot+=np.sum(wx[i:i+400]*np.exp((-1+b-1j*xi)*x[i:i+400])*(v @ W))
    a1,b1,c1,e1=(l+s+b+1j*xi)/2,(l-1+b-1j*xi)/2,(l+d-s-b-1j*xi)/2,(l+d+1-b+1j*xi)/2
    C0=np.pi**(d/2)*gamma((d+1-sp)/2)/((sp-1)*gamma((sp-1)/2))
    return tot,-C0*np.exp(loggamma(a1)+loggamma(b1)-loggamma(c1)-loggamma(e1))
for a in [(4,2.,-.15,0,.7),(4,2.,-.15,1,.7),(4,2.,-.15,2,1.3),(3,2.5,-.2,0,.4),(3,2.5,-.2,1,1.1),(5,3.,-.2,0,2.),(2,1.5,-.1,1,.9),(4,2.,-.05,1,.02)]:
    I,F=test(*a); print(a,'quadrature %.6f%+.6fi'%(I.real,I.imag),' formula %.6f%+.6fi'%(F.real,F.imag),' m_l=%.5f'%(-a[4]*F.imag))
