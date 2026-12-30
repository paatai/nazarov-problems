# Curated by Paata Ivanisvili
"""Theorem 7: explicit bodies for which |s-g|/size and |s-b|/size exceed the values of thin cones. Ball arithmetic for the final parameters."""
import sys
from math import *
from scipy.optimize import minimize
def planar(kind,p,arbmode=False):
    if arbmode:
        from flint import arb,ctx; ctx.prec=120
        F=lambda x:arb(str(x)) if isinstance(x,(int,float,str)) else x; S=lambda x:x.sqrt(); AT=lambda x:x.atan(); AS=lambda x:x.asin(); PI=arb.pi()
    else: F=float; S=sqrt; AT=atan; AS=asin; PI=pi
    a,mu=F(p[0]),F(p[1]); one=F(1)
    def arc(u,v):   # integrals over [u,v] of sqrt(1-y^2), y sqrt(1-y^2), asin y
        P=lambda y:(y*S(one-y*y)+AS(y))/2; Q=lambda y:-(one-y*y)*S(one-y*y)/3; R=lambda y:y*AS(y)+S(one-y*y)
        return P(v)-P(u),Q(v)-Q(u),R(v)-R(u)
    if kind=='D':     # heights 0..H, H=sqrt(1-a^2) (arcs of radius 1 about the opposite corners (-a,0),(a,0) meet at height H); diam=1 if the width is <=1
        H=S(one-a*a); q=one+mu*mu; T=(-2*a*mu+S(4*a*a*mu*mu+q*(one-4*a*a)))/q; I0,I1,I2=arc(T,H)
        A=2*(a*T+mu*T*T/2+I0-a*(H-T)); M=2*(a*T*T/2+mu*T*T*T/3+I1-a*(H*H-T*T)/2); s=H/2+(T*AT(mu)-I2)/PI; return H,A,M,2*a,s,one,2*(a+mu*T)
    # R: unit disc, bottom edge at height -sqrt(1-a^2), sides to the arc at height c=cos(alpha); mu is c
    yb=-S(one-a*a); c=mu; w=S(one-c*c); H=one-yb; sl=(w-a)/(c-yb); T=c-yb; I0,I1,I2=arc(c,one)
    A=2*(a*T+sl*T*T/2+I0); M=2*(a*T*T/2+sl*T*T*T/3+I1-yb*I0); s=H/2+(T*AT(sl)-I2)/PI; return H,A,M,2*a,s,one,2*w
def excess(kind,p,k,arbmode=False):
    H,A,M,l0,s,size,w=planar(kind,p,arbmode); g=(6*M+k*l0*H*H)/((k+3)*(2*A+k*l0*H)); d=k+2; c=(d-1)/(2*(d+1)) if (kind=='D' and not arbmode) else None
    if arbmode:
        from flint import arb; c=arb(d-1)/(2*(d+1)) if kind=='D' else arb(d-1)/(d+1)
    elif kind=='R': c=(d-1)/(d+1)
    return s-g-c*size,w
if __name__=="__main__":
    print('ball arithmetic (excess of |s-g|/size over the value of thin cones, dimension d; for |s-b| replace d by d+1):')
    for kind,p,d in (('D',('0.0646','0.5198'),7),('R',('0.131','0.7543'),9)):
        e,w=excess(kind,p,d-2,True); H,A,M,l0,s_,one,_=planar(kind,p,True); print(kind,'a=%s, second parameter %s, d=%d: excess'%(p[0],p[1],d),e.str(8),' width',w.str(8),' s=',s_.str(8),' height',H.str(8),' 3M/A-H=',(3*M/A-H).str(5))
    print('floating point search for the best parameters of the family:')
    for kind in 'DR':
        for d in range(4,10):
            k=d-2; best=(9,None)
            for a0 in (.01,.05,.1):
                for m0 in ((.3,.5,.8) if kind=='D' else (.3,.6,.8)):
                    f=lambda p:9 if not(1e-6<p[0]<.45 and (0<p[1]<3 if kind=='D' else -.2<p[1]<.999)) else -excess(kind,p,k)[0]+100*max(0,excess(kind,p,k)[1]-1 if kind=='D' else 0)
                    r=minimize(f,[a0,m0],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=2000))
                    if r.fun<best[0]: best=(r.fun,r.x)
            print('%s d=%d: excess %.6f at %s width %.4f'%(kind,d,-best[0],best[1],excess(kind,best[1],k)[1]))
