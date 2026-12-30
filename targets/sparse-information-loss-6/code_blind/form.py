# Curated by Paata Ivanisvili
# The normalized form I_1 of (2.2), n=3, m=2, computed directly from the definition (floating point; vectorised).
import numpy as np
q=0.5; n=3; m=2; NN=6
TAB=dict(
phi=[20,0.7345,5.0026,3.8373,-9.8883,5.1535,-0.5301],
psi=[-4.2324,4.3121,-18.2513,20,3.2495,-20,10.2618],
eta1=[9.8686,19.9998,-18.2408,-19.9999,6.6363,19.9999,-10.3983],
eta2=[0.7054,1.4286,-1.3029,-1.4286,0.4741,1.4285,-0.7427],
a=[-2.8533,-2.0824,1.9278,2.7868,-2.7205,-1.3177,1.9179],
b=[2.9783,0.2054,1.3515,-0.2358,-13.0774,19.9999,-12.012],
g=[-4.5321,-0.0449,2.9044,-3.0556,-2.9312,1.3063,2.8528])
P1=np.polynomial.polynomial
def chi(name): return np.array(TAB[name],float)
def jet(co,d,c,s):
    """f=|F|^d chi(P/|F|) at |F|=1, P=c, |V|=s (V=s e1). returns f, f_P, f_r (r=|V|), f_PP, f_Pr, f_rr"""
    x0=P1.polyval(c,co); x1=P1.polyval(c,P1.polyder(co)); x2=P1.polyval(c,P1.polyder(co,2))
    # with rho=|F|: f=rho^d chi(c). dc/dP=(1-c^2)/rho = s^2, dc/dr=-c s /rho ; drho/dP=c, drho/dr=s
    f=x0; fP=d*c*x0+s*s*x1; fr=d*s*x0-c*s*x1
    # second derivatives through the functions fP=rho^(d-1) A(c), A=d c x0+(1-c^2) x1 ; fr=rho^(d-1) s B(c), B=d x0-c x1 (s=r/rho)
    A=fP; A1=d*x0+d*c*x1-2*c*x1+(1-c*c)*x2
    fPP=(d-1)*c*A+s*s*A1; fPr=(d-1)*s*A-c*s*A1
    B=d*x0-c*x1; B1=d*x1-x1-c*x2
    # f_r = r * rho^(d-2) B(c): f_rr = rho^(d-2) B + r * d/dr[rho^(d-2) B]
    frr=B+s*((d-2)*s*B-c*s*B1)
    k=B   # f_r/r
    return f,fP,fr,fPP,fPr,frr,k
def I1(T,D,p,S,c,s):
    """arrays: T (N,), D (N,3,3), p (N,3), S (N,), c,s (N,) ; V=s e1, |F|=1. Data normalised: d_tP=T c, grad P=p c, DV=D c (t=1), Q=kap c, S=S c."""
    N=len(T); I=np.eye(3)
    Pt=T*c; pi=p*c[:,None]; DD=D*c[:,None,None]; dv=np.trace(DD,axis1=1,axis2=2); Q=-Pt-dv; SS=S*c
    V=np.zeros((N,3)); V[:,0]=s
    e=np.zeros((N,3)); e[:,0]=1
    phi=chi('phi'); psi=chi('psi'); h=np.append([0.0],chi('eta1')); h2=chi('eta2'); a=chi('a'); b=chi('b'); g=chi('g')
    _,FP,Fr,FPP,FPr,Frr,Fk=jet(phi,q,c,s)
    FVV=Fk[:,None,None]*I+(Frr-Fk)[:,None,None]*np.einsum('ni,nj->nij',e,e); FPV=FPr[:,None]*e
    Ps,PsP,Psr=jet(psi,q-2,c,s)[:3]
    H,HP,Hr=jet(h,q-1,c,s)[:3]; H2,H2P,H2r=jet(h2,q-2,c,s)[:3]
    a0,aP,ar=jet(a,q-2,c,s)[:3]; b0,bP,br=jet(b,q-4,c,s)[:3]; g0,gP,gr=jet(g,q-3,c,s)[:3]
    dtV=pi; Dpi=np.einsum('nij,nj->ni',DD,pi); D2=np.einsum('nij,njk->nik',DD,DD); nD=np.einsum('nij,nij->n',DD,DD); pp=(pi**2).sum(1)
    dt=lambda fP,fr: fP*Pt+fr*(e*pi).sum(1)
    De=np.einsum('nij,nj->ni',DD,e)
    gr_=lambda fP,fr: fP[:,None]*pi+fr[:,None]*De            # gradient: d_k f = f_P pi_k + f_r (D e)_k
    DVv=np.einsum('nij,nj->ni',DD,V)
    A=FP*Q
    B=FPP*(pp-Pt*dv)+np.einsum('nij,ni,nj->n',FVV,pi,pi)-Pt*np.einsum('nij,nij->n',FVV,DD)+(FPV*(Dpi-dv[:,None]*pi)).sum(1)
    B+=-Ps*(dv**2-nD)-(gr_(PsP,Psr)*(V*dv[:,None]-DVv)).sum(1)
    R=A+B-H*(Q-SS)-Q*dt(HP,Hr)+2*Q**2*H2-2*Q*SS*H2+Q**2*dt(H2P,H2r)
    Nij=dv[:,None,None]*DD-D2; Li=Dpi-dv[:,None]*pi
    al=a0[:,None,None]*I+b0[:,None,None]*np.einsum('ni,nj->nij',V,V); be=g0[:,None]*V
    R+=2*(np.einsum('nij,nij->n',al,Nij)+(be*Li).sum(1))
    VV=np.einsum('ni,nj->nij',V,V)
    dtal=dt(aP,ar)[:,None,None]*I+dt(bP,br)[:,None,None]*VV+b0[:,None,None]*(np.einsum('ni,nj->nij',pi,V)+np.einsum('ni,nj->nij',V,pi))
    ga=gr_(aP,ar); gb=gr_(bP,br); gg=gr_(gP,gr)
    dkal=np.einsum('nk,ij->nkij',ga,I)+np.einsum('nk,nij->nkij',gb,VV)+b0[:,None,None,None]*(np.einsum('nki,nj->nkij',DD,V)+np.einsum('ni,nkj->nkij',V,DD))
    dtbe=dt(gP,gr)[:,None]*V+g0[:,None]*pi
    dkbe=np.einsum('nk,ni->nki',gg,V)+g0[:,None,None]*DD
    Z=np.einsum('nk,nij->nkij',pi,DD)-np.einsum('nik,nj->nkij',DD,pi)
    T3=np.einsum('nij,nij->n',dtal,Nij)-np.einsum('nkij,nkij->n',dkal,Z)-np.einsum('niij,nj->n',dkal,dv[:,None]*pi-Dpi)
    T3+=(dtbe*Li).sum(1)-np.einsum('nki,nki->n',dkbe,-np.einsum('nk,ni->nki',pi,pi)+np.einsum('nik,n->nki',DD,Pt))-np.einsum('nii->n',dkbe)*(pp-dv*Pt)
    R+=T3
    return R/c
def constraints(T,D,p):
    kap=-T-np.trace(D,axis1=1,axis2=2); z=1-T
    M=np.zeros((len(T),4,4)); M[:,0,0]=z; M[:,0,1:]=p; M[:,1:,0]=p; M[:,1:,1:]=m*np.eye(3)-D
    return kap,z,NN+T-kap,np.linalg.eigvalsh(M)[:,0],kap*z-0.5*(p**2).sum(1)
