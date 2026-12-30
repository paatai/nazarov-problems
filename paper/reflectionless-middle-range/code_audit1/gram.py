# Curated by Paata Ivanisvili
# Direct test of (4.17) (not rigorous): the quadratic form Q of (4.15), computed as an integral over R^3 without the extension and without the matrix,
# on the span of Gaussian densities with centres on the axis (angular modes 0 and 1). Printed: smallest eigenvalues relative to the diagonal,
# and the smallest value of Q on the unit sphere of the normalized form (all real coefficients, so more than (4.17) needs).
import numpy as np, sys
from endtoend import setup, funcs, coords, part, pot
from math import pi
def basis():
    B=[(0.,t) for t in (.12,.3,.7,1.6,4.,10.)]+[(1.,t) for t in (.12,.3,.7)]
    B+=[(q,abs(q)*.35) for q in (-6.,-2.5,-1.2,-.5,-.2,.2,.45,2.2,5.)]+[(1+e,abs(e)*.4) for e in (-.3,-.12,.12,.3,.6)]+[(q,.5*abs(q)) for q in (-3.5,-.8,3.2)]
    return B
def gram(s,B,mode,dl=.06,no=72):
    sp,l,m,E=setup(s); x,w=np.polynomial.legendre.leggauss(no); om=(x+1)*pi/2; w=w*pi/2; n=len(B); Q=np.zeros((n,n)); one=np.array([1.]); z0=np.array([0.])
    U0=np.array([pot(sp,[(1.,q,t)],one,z0,z0)[0][0] for q,t in B]) if mode==0 else np.zeros(n)
    for center in (0,1):
        for Lz in np.arange(-36,5.5,dl):
            p1,q,h,pp,lr,lp,lg,g=coords(center,np.full(no,Lz),om); n0,H,HA,HB,hh,A,BB=funcs(s,sp,l,m,E,lr,lp,lg,h,pp,g,center==0); rs=np.exp(-(s+1)*lr)
            D=[];F=[]; ms=np.exp(3*Lz)*2*pi*np.sin(om)*part(center,lr,lp)*w*dl
            for i,(q0,tau) in enumerate(B):
                d=(2*pi*tau**2)**-1.5*np.exp(-((p1-q0)**2+q*q)/(2*tau**2)); u,u1,ur,_=pot(sp,[(1.,q0,tau)],p1,q,0*q)
                if mode==0: D.append(d); F.append(-rs*((p1-1)*u1+q*ur)+n0*rs*(u-U0[i])+H*u-hh*U0[i])
                else: # density (y_2/tau) d(y): potential -tau d/dy_2 u = -tau (ur/r) y_2; K.grad of (f(y1,r) y_2) = y_2 (K.grad f)+K_2 f ; average of y_2^2 = r^2/2
                    e=1e-4*np.maximum(np.sqrt(pp),1e-9); f=-tau*ur/q; fa=lambda a,b:-tau*pot(sp,[(1.,q0,tau)],a,b,0*b)[2]/b
                    f1=(fa(p1+e,q)-fa(p1-e,q))/(2*e); e2=1e-4*q; fr=(fa(p1,q+e2)-fa(p1,q-e2))/(2*e2)
                    D.append(d/tau*q*q/2); F.append(-rs*((p1-1)*f1+q*fr+f)+(n0*rs+H)*f)
            D=np.array(D);F=np.array(F); Q+=(D*ms) @ F.T
    return (Q+Q.T)/2,U0
if __name__=='__main__':
    B=basis()
    for s in (1.333,1.3667,1.4):
        for mode in (0,1):
            Q,U0=gram(s,B,mode,dl=float(sys.argv[1]) if len(sys.argv)>1 else .06); d=np.sqrt(np.abs(np.diag(Q))); e,v=np.linalg.eigh(Q/np.outer(d,d))
            r='' if mode else ' min Q/u(e1)^2 = %.4g'%(1/(U0 @ np.linalg.solve(Q,U0)))
            print('s=%.4f mode %d: %d functions, diagonal min %.3g, smallest eigenvalues'%(s,mode,len(B),np.diag(Q).min()),' '.join('%.3g'%y for y in e[:5]),r,flush=True)
