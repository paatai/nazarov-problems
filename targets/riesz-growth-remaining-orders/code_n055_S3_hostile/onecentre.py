# Curated by Paata Ivanisvili
# Test of the algebra of Proposition 4.1 for smooth, non-stationary densities n on R^4 (sums of Gaussians on the x_1 axis, centre y = 0, not symmetric).
# Without stationarity the proof gives:  int g (v-v(0)) n dx + int (b/r^2) x.V n dx = [h+H]/(2 Lambda) + int (2 b r^3 + 2 xi r) k dr.
import numpy as np
from numpy import trapezoid as tz
om=2*np.pi**2
def pieces(cs,X,Y):                     # n, v, V1, V2 at (x_1, |x'|) = (X,Y)
    n=v=V1=V2=0
    for w,c,s in cs:
        d2=((X-c)**2+Y**2)/s**2; d2=np.maximum(d2,1e-12); e=np.exp(-d2)
        F=np.pi**2*(1-(1+d2)*e)*s**4            # nu(B_rho)
        pot=.5*np.pi**2*s**2*(1-e)/d2                # v = int_rho^infty nu(B)/rho^3
        n=n+w*e; v=v+w*pot; f=w*F/(d2*s*s)**2; V1=V1+f*(X-c); V2=V2+f*Y
    return n,v,V1,V2
def test(cs,r1,r2,nr=6001,nt=801,Rm=4000.):
    r=np.exp(np.linspace(np.log(1e-5),np.log(Rm),nr)); th=(np.arange(nt)+.5)/nt*np.pi; w=np.sin(th)**2; w=w/w.sum()   # sphere mean on S^3
    R,T=np.meshgrid(r,th,indexing='ij'); X=R*np.cos(T); Y=R*np.sin(T); n,v,V1,V2=pieces(cs,X,Y); v0=pieces(cs,np.array(0.),np.array(1e-9))[1]
    mean=lambda f:(f*w).sum(1); U=v0-v; Vr=V1*np.cos(T)+V2*np.sin(T)
    L=np.log(r2/r1); xi=np.clip(np.log(r/r1)/L,0,1); g=xi/r**4
    # b = xi/r^2 + int_r^infty t^-2 xi' dt, xi' = 1/(L t) on (r1,r2)
    lo=np.clip(r,r1,r2); b=xi/r**2+(lo**-2.-r2**-2.)/(2*L)
    h=mean(U**2)/r**2; k=mean((Vr/R-U/R**2)**2)
    cum=np.concatenate([[0],np.cumsum(.5*(r[1:]**2*h[1:]+r[:-1]**2*h[:-1])*np.diff(np.log(r)))])+.5*r[0]**2*h[0]; H=2*cum/r**2
    at=lambda f,x: np.interp(np.log(x),np.log(r),f)
    lhs=tz(g*mean((v-v0)*n)*om*r**4,np.log(r))+tz(b/r**2*mean(R*Vr*n)*om*r**4,np.log(r))
    rhs=(at(h+H,r2)-at(h+H,r1))/(2*L)+tz((2*b*r**3+2*xi*r)*k*r,np.log(r))
    p=mean(U)/r; NB=np.concatenate([[0],np.cumsum(.5*(mean(n)[1:]*r[1:]**4+mean(n)[:-1]*r[:-1]**4)*np.diff(np.log(r)))])*om+om*mean(n)[0]*r[0]**4/4; P=np.concatenate([[0],np.cumsum(.5*(NB[1:]/r[1:]**2+NB[:-1]/r[:-1]**2)*np.diff(np.log(r)))])+om*mean(n)[0]*r[0]**2/8
    dp=NB/r**4-P/r**2; print("LHS %.8f RHS %.8f | mean U = P: %.1e | min(k-p'^2)/max k: %.1e"%(lhs,rhs,abs(mean(U)-P).max()/P.max(),(k-dp**2).min()/k.max()))
test([(1.,.7,.5),(2.,-1.1,.8)],.1,.6); test([(1.,.7,.5),(2.,-1.1,.8),(.5,.1,.2)],.02,.9); test([(1.,.3,.4)],.05,.3)
