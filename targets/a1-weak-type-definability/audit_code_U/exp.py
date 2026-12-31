# Curated by Paata Ivanisvili
# audit of (4.2) and (7.1) in constructor_S.md by high precision arithmetic (own formulas for Phi, tau, L_u)
from mpmath import mp, mpf, quad, sqrt, log, findroot, diff
mp.dps=90
def run(lam):
    lam=mpf(lam); delta=mpf(2)**(-lam); kap=delta/lam
    A=lambda t:t*(1-t); dA=lambda t:1-2*t
    k=lambda t:(1-t)*(mpf(1)/5+2*t-3*t*t); dk=lambda t:-(mpf(1)/5+2*t-3*t*t)+(1-t)*(2-6*t)
    S=lambda t:lam*A(t)+k(t); dS=lambda t:lam*dA(t)+dk(t)
    rho=mpf(3); p=rho*delta; m=1-sqrt(1-kap*p)
    f=lambda t:kap*dS(t)/(1+sqrt(1+kap*dS(t)))        # sqrt(1+x)-1 without cancellation
    pts=lambda a:[a,(a+1)/2,1]
    Phi=lambda u:1-m-(1-u)-quad(f,pts(u))
    tau=lambda u:u+kap*S(u)
    out=[]
    for u in (mpf(1)/50,mpf(1)/3,mpf(4)/5,mpf(99)/100):
        for nu in (-3,mpf(1)/10):
            v=-delta*nu; L=kap*p+Phi(u)**2-(u-v)*tau(u); eta=v/delta+u*u/2; K=quad(k,pts(u))
            main=u*v+delta**2*(u-u**4)/12+kap*lam*A(u)*v
            out.append(((L-main)/(kap*delta)-(rho*(1-u)+u*K+k(u)*eta))*lam)
    print("Lam=%s: Lam*(error of (4.2) in units kappa delta) ="%mp.nstr(lam,5),[mp.nstr(x,4) for x in out])
    # (7.1): slope function kb(t) = 3 t log2(2/t)(1-t)+t(1-t), affine continuation of Sb = Lam A+kb below d = delta*lam (completion of Section 4, p = 0)
    L2=log(2); kb=lambda t:3*t*(1-t)*log(2/t)/L2+t*(1-t); dkb=lambda t:3*(1-2*t)*log(2/t)/L2-3*(1-t)/L2+1-2*t
    Sb=lambda t:lam*A(t)+kb(t); dSb=lambda t:lam*dA(t)+dkb(t); g=lambda t:kap*dSb(t)/(1+sqrt(1+kap*dSb(t)))
    d=delta*lam; pp=[d]+[d*mpf(10)**q for q in range(1,60) if d*mpf(10)**q<mpf(1)/5]+[mpf(1)/2,1]
    Pd=d-quad(g,pp); ue=d-Pd**2/(d+kap*Sb(d)); xc=-ue
    slope=(Sb(d)-xc/kap)/(d+xc); I=quad(kb,[0]+pp)
    print("   (7.1): [x_c-delta^2/12]/(kappa delta)-int kb = %s, times Lam: %s;  slope-Sb'(d) = %s (C9/log 2 = %s), x_c/(kappa d) = %s (1/12)"%(mp.nstr((xc-delta**2/12)/(kap*delta)-I,6),mp.nstr(lam*((xc-delta**2/12)/(kap*delta)-I),6),mp.nstr(slope-dSb(d),5),mp.nstr(3/L2,5),mp.nstr(xc/kap/d,5)))
for l in (20,40,80): run(l)
