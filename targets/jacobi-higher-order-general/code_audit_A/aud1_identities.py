# Curated by Paata Ivanisvili
# 1. F(G)=Q/2 with Q=M+sum C_i+R (Lemma 1, (4.1)) for GENERAL (non-symmetric) blocks after the gauge; 2. Lemma 2 (1)-(7);
# 3. the local form (1.2) of X,Y,Z,S against the gauged one; 4. the normal form of Lemma 5: size of the error for small amplitudes.
import numpy as np
from aud_blocks import *
rng=np.random.default_rng(20261222)
from scipy.linalg import logm
def Cterms(q):
    k,mu,L=q['k'],q['mu'],q['L']; mm=np.roll(mu,1,0); mp=np.roll(mu,-1,0); L2=np.roll(L,2,0)
    return -tr(k@k@k)/3-tr(k@(mu@T(mu)+T(mm)@mm))-tr(k@(L@T(L)+T(L2)@L2))-2*tr(mu@mp@T(L))-4/3*tr(L@L@L)
def Rterm(q):
    r=0
    for L in q['L']:
        if abs(L).max()>0: r+=np.log(np.linalg.det(np.eye(len(L))+L))-np.trace(L)+np.trace(L@L)/2-np.trace(L@L@L)/3
    return -4*r
worst=0
for m in (1,2,3,4):
    e1=e2=e3=0
    for t in range(40):
        n=rng.integers(1,9); amp=0.18/m
        A=np.eye(m)+amp*rng.uniform(-1,1,(n,m,m)); B=amp*rng.uniform(-1,1,(n,m,m)); B=(B+T(B))/2
        F=F_direct(A,B); At,Bt=gauge(A,B); q=quantities(At,Bt); M,Sg=MS(q); Q=M+Cterms(q).sum()+Rterm(q)
        e1=max(e1,abs(F-Q/2)/max(1e-3,abs(F))); e2=max(e2,abs(F-F_direct(At,Bt))/max(1e-3,abs(F)))
        # local form (1.2) with the ORIGINAL blocks
        ext=4; I=np.eye(m); pad=np.repeat(I[None],ext,0); z=np.zeros((ext,m,m)); A1=np.concatenate([pad,A,pad]); B1=np.concatenate([z,B,z]); N=len(A1)
        L=sqrtm_sym(A1@T(A1)); R=sqrtm_sym(T(A1)@A1); V=np.linalg.solve(L,A1); Lp=np.roll(L,-1,0); Nn=(R@Lp+Lp@R)/2-I
        mu=((-1.0)**(np.arange(N)+1))[:,None,None]*(B1@A1+A1@np.roll(B1,-1,0)); Rm=np.roll(R,1,0); Vm=np.roll(V,1,0); N2=np.roll(Nn,2,0)
        P1=V@Nn@T(V); P2=T(Vm)@N2@Vm; Xl=2*I-Rm@Rm-L@L-B1@B1-P1-P2; Yl=P1-P2; Zl=V@np.roll(V,-1,0)@T(np.roll(mu,-1,0))-mu; Sl=(Rm-L)@(Rm-L)+B1@B1
        for a,b in ((Xl,'X'),(Yl,'Y'),(Zl,'Z')): e3=max(e3,abs((a**2).sum((1,2))-(q[b]**2).sum((1,2))).max())
        e3=max(e3,abs(tr(Sl@Sl@Sl)-tr(q['S']@q['S']@q['S'])).max())
    print(f"m={m}: rel. error F=Q/2 {e1:.1e}; gauge invariance of F {e2:.1e}; local form (1.2) {e3:.1e}")
# Lemma 2
for m in (2,3):
    n=12; al=0.15*rng.uniform(-1,1,(n,m,m)); A=np.eye(m)+(al+T(al))/2; B=0.3*rng.uniform(-1,1,(n,m,m)); B=(B+T(B))/2
    q=quantities(A,B); A,B,h,k,mu,X,Y,Z,D,S=[q[c] for c in ('A','B','h','k','mu','X','Y','Z','D','S')]; up=lambda x,j=1:np.roll(x,-j,0); N=len(A)
    al=A-np.eye(m); sig=up(al,-1)+al; tau=B+up(B); W=(q['L']-T(q['L']))/2; s=(mu+T(mu))/2; w=(mu-T(mu))/2; a=(h+up(h))/2; b=(h-up(h))/2; e=((-1.0)**np.arange(N))[:,None,None]; x=e*D
    c=lambda P,Q:P@Q-Q@P; ac=lambda P,Q:P@Q+Q@P; rho=c(up(sig),up(B))/2-c(up(D)+up(sig),tau)/4
    err=[abs(k+S+2*up(h,-1)).max(),abs(a-(up(Y)-up(X)-up(S))/4).max(),abs(up(h,-1)-sig-sig@sig/4+D@D/4).max(),abs(W-c(up(D),up(sig))/4).max(),
         abs(s+e*ac(A,tau)/2).max(),abs(w+e*(c(up(D),up(B))/2+rho)).max(),abs(e*b-ac(up(A),up(x,2)-up(x))/4).max(),abs(up(s)-s-(Z+T(Z))/2).max(),abs(b+up(b)+up(Y,2)/2).max()]
    u=2*b; v=-e*s; P=(up(B)+1j*up(D))@(v+1j*u); S1=up(S)
    lhs=6*tr(S1@b@b)+1.5*tr(S1@s@s)-6*tr(b@c(w,s)); rhs=1.5*(abs(P)**2).sum((1,2))-3*tr(rho@c(v,u))
    print(f"m={m}: Lemma 2 (1)-(6) max error {max(err):.1e}; (7) {abs(lhs-rhs)[2:-3].max():.1e}, size of -6tr b[w,s]: {abs(tr(b@c(w,s))).max()*6:.1e}")
