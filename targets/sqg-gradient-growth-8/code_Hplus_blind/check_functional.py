# Curated by Paata Ivanisvili
# Check of the identity 6.3 (transport part, kappa = 0) and of the jump inequality in 6.4
# for smooth test functions f, g (f need not be monotone in x).
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
X=9.0; nx=6001; x=np.linspace(-X,X,nx); dx=x[1]-x[0]
Yb=3.5; ny=141; y=np.linspace(-Yb,Yb,ny); dy=y[1]-y[0]
XX,YY=np.meshgrid(x,y,indexing='ij')
e=1e-4
def d(F,ax):   # derivative of a function of (x,y) by central differences (functions given analytically)
    h=1e-5
    return (lambda a,b:(F(a+h,b)-F(a-h,b))/(2*h)) if ax==0 else (lambda a,b:(F(a,b+h)-F(a,b-h))/(2*h))
g0=lambda a,b: np.tanh(a*(1+0.2*np.sin(b)))
f0=lambda a,b: np.tanh(a*(1+0.3*np.cos(b+0.5))+0.9*np.sin(3*a)*np.exp(-a*a)*np.sin(2*b)+0.2*a*np.exp(-a*a))
lam=0.7
Ps=lambda a,b: lam*a*b+0.15*a*np.sin(b+0.3)*np.exp(-a*a/4)+0.1*a*np.log(1+1/(a*a+0.05))
R =lambda a,b: 0.2*a*np.exp(-a*a-b*b/2)*np.cos(a*a+1.3*b)
Pt=lambda a,b: Ps(a,b)+R(a,b)
u1s=lambda a,b:-d(Ps,1)(a,b); u2s=lambda a,b:d(Ps,0)(a,b)
u1t=lambda a,b:-d(Pt,1)(a,b); u2t=lambda a,b:d(Pt,0)(a,b)
phi=np.exp(-y**2); dphi=-2*y*np.exp(-y**2)
G=g0(XX,YY); F=f0(XX,YY)
gx=d(g0,0)(XX,YY); gy=d(g0,1)(XX,YY); fx=d(f0,0)(XX,YY); fy=d(f0,1)(XX,YY)
gt=-(u1s(XX,YY)*gx+u2s(XX,YY)*gy); ft=-(u1t(XX,YY)*fx+u2t(XX,YY)*fy)
def functional(Fa,Ga):
    tot=0; 
    for j in range(ny):
        gg=Ga[:,j]; ff=Fa[:,j]
        cs=CubicSpline(x,gg); IG=cs.antiderivative()
        # inverse of g by Newton from linear interpolation
        q=np.clip(ff,gg[0]+1e-13,gg[-1]-1e-13)
        xi=np.interp(q,gg,x)
        for _ in range(4): xi=np.clip(xi-(cs(xi)-q)/np.maximum(cs(xi,1),1e-14),-X,X)
        P=(xi-x)*ff-(IG(xi)-IG(x))
        tot+=phi[j]*np.trapezoid(P,x)
    return tot*dy
num=(functional(F+e*ft,G+e*gt)-functional(F-e*ft,G-e*gt))/(2*e)
# right side of 6.3
T1=T2=T3=PP=0
gl,wl=np.polynomial.legendre.leggauss(12)
for j in range(ny):
    yy=y[j]; gg=G[:,j]; ff=F[:,j]
    cs=CubicSpline(x,gg); IG=cs.antiderivative()
    def inv(q):
        q=np.clip(q,gg[0]+1e-13,gg[-1]-1e-13); xi=np.interp(q,gg,x)
        for _ in range(4): xi=np.clip(xi-(cs(xi)-q)/np.maximum(cs(xi,1),1e-14),-X,X)
        return xi
    mid=(ff+gg)/2; half=(ff-gg)/2
    a1=u1s(x,yy); a2=u2s(x,yy); I1=0;I2=0;Y1=0
    for s,wt in zip(gl,wl):
        xg=inv(mid+half*s); dyx=-d(g0,1)(xg,yy)/d(g0,0)(xg,yy)
        I1=I1+wt*half*(u1s(xg,yy)-a1); I2=I2+wt*half*(u2s(xg,yy)-a2)*dyx; Y1=Y1+wt*half*dyx
    xi=inv(ff); P=(xi-x)*ff-(IG(xi)-IG(x))
    T1+=phi[j]*np.trapezoid(I1,x); T2-=phi[j]*np.trapezoid(I2,x)
    T3+=dphi[j]*np.trapezoid(u2t(x,yy)*P,x)
    PP+=phi[j]*np.trapezoid(d(R,1)(x,yy)*(ff-gg)+d(R,0)(x,yy)*Y1,x)
rhs=np.array([T1,T2,T3,PP])*dy
print('A =',functional(F,G)); print('dA/dt numerically:',num); print('T1,T2,T3,P:',rhs,' sum:',rhs.sum())

# Check of the pointwise inequalities (6.3) for g_x = the two-sided model of p0 in (5.1), b = 1:
# p0 ~ s/(x^2+hb^2) + h1^(2m-1)/(x^2+hb^2)^m, hb = h1+s.
from scipy.integrate import cumulative_trapezoid
def test63(h1,s,m=8):
    xs=np.concatenate([[0],np.logspace(-6,3,20001)])*max(h1,s)
    hb=h1+s; p=s/np.pi*2/(xs**2+hb**2)+h1**(2*m-1)*(xs**2+hb**2)**(-m)
    P0=cumulative_trapezoid(p,xs,initial=0); P1=cumulative_trapezoid(p*xs,xs,initial=0)
    hb=h1+s; idx=np.arange(1,len(xs),97); ra=rb=rc=0
    for i in idx:
        w=np.abs(P0[idx]-P0[i]); Phi=np.abs((P1[idx]-P1[i])-xs[i]*(P0[idx]-P0[i])); X=xs[idx]; xi=xs[i]
        ok=Phi>1e-12*np.max(Phi); r1=w**2/(p[i]*np.where(ok,Phi,np.inf)); r2=xi*w/np.where(ok,Phi,np.inf)
        A=(X>=xi/2)&(X<=2*xi); B=~A; exc=(xi>=hb)&(X<xi/2)
        ra=max(ra,np.max(np.where(A,r1,0))); rb=max(rb,np.max(np.where(B,r2,0))); rc=max(rc,np.max(np.where(B&~exc,r1,0)))
    return ra,rb,rc
for h1,s in [(1,1e-3),(1,1),(1e-3,1),(1,0.05)]:
    print('h1,s=',h1,s,' sup w^2/(p0 Phi) on (a), x|w|/Phi on (b), w^2/(p0 Phi) on (c):',[round(float(v),2) for v in test63(h1,s)])
