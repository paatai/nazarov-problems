# Curated by Paata Ivanisvili
# Paper audit 2, own test of Lemma 9.2 (evidence only): c^2 D_i(alpha) -> I_{2i} L(A_alpha)+I_{2i+2} m(A_alpha) for long bodies with exact spherical ends.
# The solutions a^0 on [0,v_c), normalized by int_0^1 a=1, int_0^1 v^2a=0 and by 0, 1, are computed by collocation (least squares) in the basis T_k(y)/(1+v^2), y=(v^2-1)/(v^2+1) rescaled to [0,v_c]; no Volterra solver.
import numpy as np
from numpy.polynomial.legendre import leggauss
xg,wg=leggauss(40)
def pan(e): e=np.asarray(e,float); h=np.diff(e)/2; return ((e[1:]+e[:-1])[:,None]/2+h[:,None]*xg).ravel(),(h[:,None]*wg).ravel()
Z=2.
def bump(v): q=np.maximum(1-(v/Z)**2,1e-300); return np.where(abs(v)<Z,np.exp(1-1/q),0.)
PSI={"bump":bump,"v^2 bump":lambda v:4*v*v*bump(v),"mixed":lambda v:(.25+3*v*v)*bump(v)*.5}
class Body:
    def __init__(s,psi,c):
        v,w=pan(np.linspace(0,Z,9)); s.p0=(psi(v)*w).sum(); s.p1=(v*psi(v)*w).sum(); s.c=c; s.psi=psi; s.nu=1-s.p1/c**2; s.th=s.p0/c**2
        q=np.hypot(s.nu,s.th); s.r=(1-s.th*c)/q; s.vc=(c+s.r*s.th/q)/(s.r*s.nu/q); s.b=np.sqrt((c/s.r)**2-1)
        g=np.linspace(0,Z,4001); f=psi(g); I0=np.concatenate(([0],np.cumsum((f[1:]+f[:-1])/2*np.diff(g)))); I1=np.concatenate(([0],np.cumsum((g[1:]*f[1:]+g[:-1]*f[:-1])/2*np.diff(g)))); s.g,s.I0,s.I1=g,I0,I1
    def k(s,r,v):
        A=np.interp(v,s.g,s.I0); B=np.interp(v,s.g,s.I1); G=1+(v*A-B)/s.c**2; G1=A/s.c**2; N=1-B/s.c**2; return (N+r*s.psi(v)/s.c**2)/(G*G+r*(N*N+G1*G1))**1.5
T4=lambda q:8*q**4-8*q**2+1
class Cyl:                      # limit object: infinite cylinder
    vc=np.inf
    def k(s,r,v): return (1+r)**-1.5
def basis(K,v): y=(v*v-1)/(v*v+1); return np.cos(np.arange(K)[:,None]*np.arccos(np.clip(y,-1,1)))/(1+v*v)
def eqrow(B,P,K):              # int_0^P k a T4 dv/sqrt(P^2-v^2): v=P sin(q); panels resolve v~1 (q~1/P) and the peak of the kernel at q=pi/2 (width ~1/P)
    vj=np.array([0,.25,.5,.75,1,1.5,2,3,4,6,8,12,18,27,40,60,90,130]); e=np.concatenate((np.arcsin(vj[vj<.7*P]/P),np.pi/2-np.concatenate((np.geomspace(min(.75,40/P),min(.4,.25/P),12),[0])))); e=np.unique(e); q,w=pan(e); v=P*np.sin(q); r=(P*np.cos(q))**2; return basis(K,v)@(B.k(r,v)*T4(np.sin(q))*w)
def solve(B,K=70,Pmax=None):
    Pm=B.vc if np.isfinite(B.vc) else 150.; P=np.unique(np.concatenate((np.geomspace(.02,Pm*.9999,260),np.linspace(.05,min(6,Pm),160)))); M=np.array([eqrow(B,p,K) for p in P]); M/=np.linalg.norm(M,axis=1)[:,None]
    # normalization of the two-dimensional solution space by the robust functionals int_0^1 a dv and int_0^1 v^2 a dv. (Imposing a(0), a''(0)/2 at the point v=0 is ill-posed in a
    # least-squares fit: a narrow spike at v=0 changes them at no cost.) Lemma 9.2 is linear in the solution, so every such normalization tests it.
    vn,wn=pan(np.linspace(0,1,5)); C=np.vstack((basis(K,vn)@wn,basis(K,vn)@(wn*vn**2))); W=1e2
    X=[np.linalg.lstsq(np.vstack((M,W*C)),np.concatenate((np.zeros(len(M)),W*np.array(d))),rcond=1e-12) for d in ((1.,0.),(0.,1.))]; return np.array([x[0] for x in X]),[np.linalg.norm(M@x[0])/np.sqrt(len(M)) for x in X]
def D(B,co,K):
    x,w=pan(B.b/B.vc*(1-np.concatenate((np.linspace(1,.1,10),np.geomspace(.05,1e-9,24),[0]))[::1])); e=np.unique(np.concatenate((np.linspace(0,Z,9),np.geomspace(Z,B.vc*.5,14),B.vc*(1-np.geomspace(.5,1e-10,30)),[B.vc]))); v,wv=pan(e); a=(co@basis(K,v)); out=np.zeros((2,2))
    for xi,wi in zip(x,w):
        P=B.b/xi; r=P*P-v*v; L=(1+P*P)*(a*(B.k(r,v)*T4(v/P)/np.sqrt(r)*wv)).sum(1)
        for i in (0,1): out[i]+=wi*xi**(2*i)*np.sqrt(1-xi*xi)*B.b**2/(xi*xi+B.b**2)*L
    return out*B.c**2
if __name__=="__main__":
    K=70; C=Cyl(); cA,res=solve(C,K); I=(np.pi/4,np.pi/16,np.pi/32); t,wt=pan(np.linspace(0,np.pi/2,60)); v=np.tan(t); A=cA@basis(K,v); m=(A*(1+v*v)*wt).sum(1); print("cylinder: residuals %.1e %.1e ; m(A_1)=%.5f m(A_2)=%.5f"%(*res,*m))
    vv,ww=pan(np.linspace(0,Z,9))
    for name,psi in PSI.items():
        L=((cA@basis(K,vv))*psi(vv)*ww).sum(1); lim=np.array([I[0]*L+I[1]*m,I[1]*L+I[2]*m]); dl=np.linalg.det(lim); As=m[1]*cA[0]-m[0]*cA[1]; As=As/(basis(K,np.array([0.])).T@As); print("%-9s limit matrix"%name,np.round(lim,4).tolist()," det %.5f ; int psi A_* = %.5f"%(dl,(As@basis(K,vv)*psi(vv)*ww).sum()))
        for c in (10.,20.,40.,80.):
            B=Body(psi,c); co,rs=solve(B,K); d=D(B,co,K); vt=np.array([.25,.5,.75,.98])*B.vc; print('      residuals %.1e %.1e ; v^2 a(v) at v/v_c=.25,.5,.75,.98:'%tuple(rs),np.round((co@basis(K,vt))*vt**2,4).tolist()); print("   c=%3d: c^2 D ="%c,np.round(d,4).tolist()," det %.5f  max deviation %.4f (times c: %.2f)"%(np.linalg.det(d),abs(d-lim).max(),abs(d-lim).max()*c),flush=True)
