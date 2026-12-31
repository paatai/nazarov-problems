# Curated by Paata Ivanisvili
"""Audit: own floating point construction of the candidate from the rule of Theorem A (dual parametrisation by lambda), scaled variables, double precision.
For a label s: X_s(lam) = theta of the point of H_s with slope value lam (lambda/T^4), V_s(lam) = value of V=Phi-H/c there (units phi(sqrt3)T^5).
 s non-integer: a = X_{s-}(lam - Ph(a,b)), b = X_{s+}(lam - Rh(a,b)), X_s = theta(M(a,b)), V_s = (V_{s-}+V_{s+})/2 - psih(a,b)
 integers:      a = X_i(lam - Ph(a,b)), Rh(a,b) = lam, b beyond sqrt3 (V=0)."""
import numpy as np
from numpy.polynomial import chebyshev as Ch
S3=np.sqrt(3.0)
gx,gw=np.polynomial.legendre.leggauss(28)
def RPh(T,ta,tb):
    k=(ta-tb)/2; th=(ta+tb)/2; mu=S3-T*th; h=T*k; d=1+h*h; xt=mu*k/d; xi=T*xt
    gg=xt*k*k*((S3+mu)*th+6*T*k*k+3*T**3*k**4)/(3*d*d); e=xt*xt*k*k/2
    a1=k**4; a2=xt**4; sg=1.0
    for n in range(2,140):
        e=e+(sg*a1/n-a2/n)/2; gg=gg-T*a2*xt/(2*n+1); a1=a1*h*h; a2=a2*xi*xi; sg=-sg
        if np.all(np.abs(a1)+np.abs(a2)<1e-19): break
    return e+gg,e-gg
def TMh(T,ta,tb):
    k=(ta-tb)/2; th=(ta+tb)/2; mu=S3-T*th; h=T*k; r=np.sqrt(1+h*h); return th+mu*T*k*k/(r*(1+r))
def wf(T,t): return np.exp(T*t*(S3-T*t/2))
def psih(T,ta,tb):
    ta=np.asarray(ta,float); tb=np.asarray(tb,float); s=0
    for x,w in zip(gx,gw):
        y=tb+(ta-tb)*(x+1)/2; R,_=RPh(T,ta,y); s=s+w*wf(T,y)*np.expm1(R*T**4)/T**4
    return s*(ta-tb)/4
def dFh(T,t1,t2):
    s=0
    for x,w in zip(gx,gw): s=s+w*wf(T,t2+(t1-t2)*(x+1)/2)
    return s*(t1-t2)/2
class Cheb:
    def __init__(s,lo,hi,f,deg):
        n=deg+1; s.lo=lo; s.hi=hi; y=np.cos(np.pi*(2*np.arange(n)+1)/(2*n)); v=f(lo+(hi-lo)*(y+1)/2); s.c=[Ch.chebfit(y,vi,deg) for vi in v]; s.tail=[max(abs(c[-3:]))/max(abs(c)) for c in s.c]
    def __call__(s,x,j=0): return Ch.chebval(np.clip(2*(np.asarray(x,float)-s.lo)/(s.hi-s.lo)-1,-1,1),s.c[j])      # clipped: transients of the iterations stay in the window
class Zone:
    """labels k/2^n, k=0..2^n, between the integers i and i+1"""
    def __init__(s,T,i,prev,lamlo,lamhi,deg=26):
        # prev: function (lam)->(theta,V) for the integer i (units of this zone); prev None for i=0
        s.T=T; s.i=i; s.prev=prev; s.f={}
        def left(l): return (np.ones_like(l),np.full_like(l,s.V0)) if prev is None else prev(l)
        s.left=left; s.deg=deg; s.lamlo=lamlo; s.lamhi=lamhi
    def right_int(s,l,z0):
        """integer i+1: solve Rh(a,b)=l, a=left(l-Ph)"""
        T=s.T; l=np.asarray(l,float); a=np.ones_like(l); b=1-2*np.full_like(l,z0)
        for it in range(200):
            R,P=RPh(T,a,b); a2=s.left(l-P)[0]; R,P=RPh(T,a2,b); e=1e-6; dR=(RPh(T,a2,b+e)[0]-RPh(T,a2,b-e)[0])/(2*e)
            db=-(R-l)/dR; db=np.clip(db,-0.1,0.1); b=b+db
            if np.max(np.abs(db))+np.max(np.abs(a2-a))<3e-15: break
            a=a2
        return a,b
def build(T,V0,prev,lamlo,lamhi,z0,n,deg=26,pad=0.35):
    Z=Zone(T,0 if prev is None else 1,prev,lamlo,lamhi,deg); Z.V0=V0
    w=lamhi-lamlo; lo=lamlo-pad*w; hi=lamhi+pad*w
    def fr(l):
        a,b=Z.right_int(l,z0); return TMh(T,a,b),Z.left(l-RPh(T,a,b)[1])[1]/2-psih(T,a,b)
    Z.f={0:lambda l:Z.left(l),1:None}
    return Z,fr
