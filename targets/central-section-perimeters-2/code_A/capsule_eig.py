# Curated by Paata Ivanisvili
import numpy as np
from scipy.special import lpmv, gammaln, eval_legendre
gl,gw=np.polynomial.legendre.leggauss(24)
def lnorm(l,j): return np.exp(0.5*(np.log((2*l+1)/2)+gammaln(l-j+1)-gammaln(l+j+1)))
class Op:
    def __init__(s,j,L,ns=None):
        s.j=j; s.ls=np.arange(j+(j%2),L+1,2); s.n=lnorm(s.ls,j); ns=ns or L//2+20
        x,w=np.polynomial.legendre.leggauss(2*ns); m=x>0; s.s=x[m]; s.ws=2*w[m]
        s.lam=2*np.pi*np.array([eval_legendre(l,0.0) for l in s.ls])
        s.B=np.array([s.n[i]*lpmv(j,l,s.s) for i,l in enumerate(s.ls)])
    def mat(s,rho,c,full=False):
        T=np.zeros((len(s.s),len(s.ls)))
        for i,si in enumerate(s.s):
            r=np.sqrt(1-si*si); ell=np.sqrt((c*r)**2+si**2)
            q=max(ell,1/ell)
            if ell>=1: br=np.unique(np.clip([0,.7/ell,2/ell,5/ell,15/ell,40/ell,.5,1.,np.pi/2],0,np.pi/2))
            else: br=np.pi/2-np.unique(np.clip([0,.7*ell,2*ell,5*ell,15*ell,.5,1.,np.pi/2],0,np.pi/2))[::-1]
            l=np.diff(br)/2; t=((br[1:]+br[:-1])/2)[:,None]+l[:,None]*gl; w=(l[:,None]*gw).ravel(); t=t.ravel()
            ct,st=np.cos(t),np.sin(t); y=r*ct; R,R1,R2=rho(y)
            Rt=-r*st*R1; Rtt=-r*ct*R1+(r*st)**2*R2
            Xp=Rt*ct-R*st; Zp=Rt*st+R*ct
            W=ell*(R*R+2*Rt*Rt-R*Rtt)*R*R/((ell*Xp)**2+Zp**2)**1.5
            cc=np.clip(si*ct/np.sqrt(1-y*y),-1,1); Tj=np.cos(s.j*np.arccos(cc))
            P=np.array([s.n[k]*lpmv(s.j,l_,y) for k,l_ in enumerate(s.ls)])
            T[i]=4*(P@(W*Tj*w))
        M=(s.B*s.ws)@T*(1.0 if s.j%2==0 else -1.0)
        return M/s.lam[:,None]


# Independent check of Sections 8, 9: for the exact capsule-type bodies of capsule_det.py (c = 6) the determinant of the pole conditions vanishes at w = 0.60874.
# Here the lowest eigenvalue of the full mode-4 block (Galerkin, normalized by the Funk transform) is computed for the same bodies, without using any pole condition.
from scipy.special import erf
import sys
def profile(c,w):
    E=lambda x: np.exp(-x*x); sp=np.sqrt(np.pi); e=c**-2
    qa=lambda x: x*sp/2*erf(x)-(1-E(x))/2; qa1=lambda x: sp/2*erf(x)
    qb1=lambda x: -x/2*E(x)+sp/4*erf(x); qb=lambda x: x*qb1(x)-.5*(1-(1+x*x)*E(x))
    g=lambda x:1+e*((1-w)*qa(x)+w*qb(x)); g1=lambda x:e*((1-w)*qa1(x)+w*qb1(x)); g2=lambda x:e*((1-w)+w*x*x)*E(x)
    th=g1(c); n=g(c)-c*th; nn=np.hypot(n,th); Rs=(1-th*c)/nn; rc=Rs*n/nn; zc=c+Rs*th/nn; vc=zc/rc
    def G(v):  # G, G', G''
        # sphere: rho^2+(rho v-c)^2=Rs^2, outer root rho, G=1/rho = (c v - sqrt(D)) / (c^2-Rs^2) with D=(c v)^2-(1+v^2)(c^2-Rs^2)
        K=c*c-Rs*Rs; D=np.maximum(Rs*Rs*v*v-K,1e-300); q=np.sqrt(D)
        s0=(c*v-q)/K; s1=(c-Rs*Rs*v/q)/K; s2=(Rs*Rs*K/q**3)/K
        m=v>vc; return np.where(m,s0,g(v)),np.where(m,s1,g1(v)),np.where(m,s2,g2(v))
    return G,vc
def rho_of(G,s): # radial function of K' = diag(1,1,1/s)K and its derivatives in y = sin(latitude)
    def f(y):
        C=np.sqrt(1-y*y); g,g1,g2=G(s*y/C); E=C*g; El=-y*g+s*g1/C; Ell=s*s*g2/C**3-E; E1=El/C; E2=(Ell+El*y/C)/C**2
        return 1/E,-E1/E**2,2*E1**2/E**3-E2/E**2
    return f
if __name__=="__main__":
    c=6.0; s=7.0
    G,vc=profile(c,.5); h=1e-5
    for v in (1.0,vc+1.0): print("derivative check at v=%.2f: %.1e %.1e"%(v,abs((G(v+h)[0]-G(v-h)[0])/(2*h)-G(v)[1]),abs((G(v+h)[1]-G(v-h)[1])/(2*h)-G(v)[2])))
    for L in (60,100,140):
        O=Op(4,L); r=[]
        def low(w):
            ev=np.linalg.eigvals(O.mat(rho_of(profile(c,w)[0],s),s)); x=ev[abs(ev.imag)<1e-9].real; return float(x[np.argmin(abs(x))])
        r=[low(w) for w in (0.,.4,.6,.8)]
        from scipy.optimize import brentq
        w0=brentq(low,.3,.9,xtol=1e-4) if low(.3)*low(.9)<0 else float('nan')
        print("degree <= %d: lowest eigenvalue at w=0,.4,.6,.8:"%L,[round(x,6) for x in r]," zero at w = %.4f"%w0,flush=True)
