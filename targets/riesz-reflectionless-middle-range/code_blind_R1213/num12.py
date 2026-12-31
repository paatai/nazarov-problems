# Curated by Paata Ivanisvili
# Non-rigorous evaluation of G, lam (or lam^), E for the data files of R12, R13 (double precision, Gauss-Legendre panels).
import numpy as np, sys
def load(fn):
    L=open(fn).read().splitlines(); a=[int(v) for v in L[1].split()]; b=[int(v) for v in L[2].split()]
    q=1e5 if a[0]>100000 else 1e4
    T=[l.split() for l in L[3:]]; T=[(w[0],int(w[1]),int(w[2])/q,int(w[3])/q,int(w[4])/q,int(w[5]),int(w[6])/1e9,int(w[7])/1e9) for w in T]
    assert len(T)==b[2]
    return dict(s1=a[1]/q,e=a[2]/q,sm=b[0]/1e6,hm=b[1]/1e6,T=T,mode=any(t[0]=='G' for t in T))
class Ev:
    def __init__(S,D,s):
        S.D=D; S.s=s; S.s1=D['s1']; S.e=D['e']; z=(s-D['sm'])/D['hm']; sg=s-D['sm']; S.nu=s+1; S.N=S.s1+1; S.n0=1-(S.s1-s)/2
        S.T=[(t,c,l-sg,j-sg,g+2*sg,k,c0+c1*z) for (t,c,l,j,g,k,c0,c1) in D['T']]
    def __call__(S,r,P,b1,a1,Vp,Q):       # returns lam, G, H ; a1,b1 consistent with r,P
        s,s1,e,nu,N,n0=S.s,S.s1,S.e,S.nu,S.N,S.n0; C=(1+P*P)/2; wr=Vp/r; wt=-b1/r
        lr,lP,lC=np.log(r),np.log(P),np.log(C); z0=np.zeros_like(r); pc=P*P/C
        H=z0.copy();Hr=z0.copy();HP=z0.copy();q=z0.copy();qr=z0.copy();qP=z0.copy()     # HP: P d/dP ; Hr: r d/dr
        F={t:[z0.copy(),z0.copy(),z0.copy()] for t in 'ABF'}; g0=z0.copy();gR=z0.copy();gP=z0.copy();gRR=z0.copy();gRP=z0.copy();gPP=z0.copy()
        for (t,c,l,j,g,k,co) in S.T:
            v=co*np.exp(l*lr+j*lP+g/2*lC); d=j+g/2*pc                     # P d/dP log = j + (g/2) P^2/C
            if t=='H':
                H+=v;Hr+=l*v;HP+=d*v
                jj=e-nu-l-j-g; v=co*np.exp(l*lr+jj*lP+g/2*lC); d=jj+g/2*pc; q+=v; qr+=l*v; qP+=d*v
            elif t=='G':
                g0+=v; gR+=l*v; gP+=d*v; gRR+=l*l*v; gRP+=l*d*v; gPP+=(d*d+g/2*pc*(2-pc))*v      # theta_P(P^2/C)=pc*(2-pc)
            else:
                vP=d*v*Q**k+(2*k*P*P*v*Q**(k-1) if k>0 else 0); v=v*Q**k; A=F[t]
                if c==1: A[0]+=v*r; A[2]+=(N+l)*v+Vp/P**2*vP
                else: A[0]+=v*wr; A[1]+=v*wt; A[2]+=N*v+l*v*Vp/r**2+vP
        u=n0*np.expm1(.5*e*np.log1p(np.maximum(Q,-1+1e-300)))*r**-nu if False else n0*np.where(abs(Q)<.5,np.expm1(.5*e*np.log1p(np.where(abs(Q)<.5,Q,0))),P**e-1)*r**-nu; q+=u; qr+=-nu*u; qP+=n0*e*P**e*r**-nu
        gr=lambda fr,fP:(fr/r+fP*wr/P**2,fP*wt/P**2)
        Hg=gr(Hr,HP); qg=gr(qr,qP); chi=(1+r*r)**-.5; cr=-r*(1+r*r)**-1.5; k=cr+n0*r/(np.sqrt(1+r*r)*(1+np.sqrt(1+r*r)))
        rn=r**-nu; A0=H+nu*rn; A1=H; Fa,Fb=F['A'],F['B']
        a0=-nu*n0*rn/r+.5*Hg[0]+Fa[0]; at=.5*Hg[1]+Fa[1]; al=nu*n0**2*rn/r**2+Fa[2]
        b0=nu*rn*k+H*cr+.5*chi*Hg[0]-.5*qg[0]+Fb[0]; bt=.5*chi*Hg[1]-.5*qg[1]+Fb[1]; be=-nu*n0*rn/r*k+.5*Hg[0]*cr+Fb[2]
        gc=nu*rn*k*k+H*cr*cr+chi*Hg[0]*cr-qg[0]*cr
        G=al-a0*a0/A0-at*at/A1
        if S.D['mode']:
            j1=(s1-2)/2; n1=(s1-2)/(s1+2); gg=gr(gR,gP); c0=b1*b1/r; ct=b1*(a1-1)/r    # components of b1 e_b
            Gm=(b1*b1*gg[0]+2*g0*c0,b1*b1*gg[1]+2*g0*ct); b0=b0+.5*j1*Gm[0]; bt=bt+.5*j1*Gm[1]; gc=gc+j1*Gm[0]*cr
            lapg=(gRR-gR)/r**2+(gPP-gP)/P**2+2*gRP*wr/(r*P**2)+(N-1)*(gR/r**2+gP/P**2)
            b1db=(gR/r)*(b1*b1/r)+gP*(b1*b1)/P**2             # b1 d_b ghat = g_r b1^2/r + g_P b1^2/P
            Ff=F['F']; be1=Ff[2]-.5*(b1*b1*lapg+4*b1db)
            G1=G+2*s1*H/(b1*b1); t1=be1-a0*Ff[0]/A0-at*Ff[1]/A1
        t0=be-a0*b0/A0-at*bt/A1
        lam=gc-b0*b0/A0-bt*bt/A1-t0*t0/G
        if S.D['mode']: lam=lam-n1*(Ff[0]**2/A0+Ff[1]**2/A1+t1*t1/G1)
        return lam,G,H
gx,gw=np.polynomial.legendre.leggauss(16)
def pan(x):
    x=np.asarray(x,float); m=.5*(x[1:]+x[:-1]); h=.5*(x[1:]-x[:-1]); return (m[:,None]+h[:,None]*gx).ravel(),(h[:,None]*gw).ravel()
def cells(nt=1.0,na=8):
    lh=np.log(.5); out=[]
    def ang(a,b,n): return np.linspace(a,b,n+1)
    T1=lambda a,b:np.linspace(a,b,int(np.ceil((b-a)/nt))+1)
    # polar cells about x (kind 'x') and about 0 (kind '0')
    out.append(('Dx','x',np.concatenate([T1(-60,-6),T1(-6,lh)[1:]]),ang(0,np.pi,na))); out.append(('D0','0',np.concatenate([T1(-40,-6),T1(-6,lh)[1:]]),ang(0,np.pi,na)))
    out.append(('Q+','x',T1(lh,60),ang(0,np.pi/2,na//2))); out.append(('Q-','0',T1(lh,60),ang(np.pi/2,np.pi,na//2)))
    out.append(('T','T',T1(0,60),ang(0,1,4))); out.append(('Ml','Ml',ang(0,1,8),ang(0,np.pi/2,8))); out.append(('Mr','Mr',ang(0,1,8),ang(0,np.pi/2,8)))
    return out
def geo(kind,U,V):
    Vp=Q=None
    if kind=='x': r=np.exp(U); a=1+r*np.cos(V); b=r*np.sin(V); J=r*r; P=np.sqrt(1+2*r*np.cos(V)+r*r); Vp=r*r+r*np.cos(V); Q=2*r*np.cos(V)+r*r
    elif kind=='0': P=np.exp(U); a=P*np.cos(V); b=P*np.sin(V); J=P*P; r=np.sqrt(1-2*P*np.cos(V)+P*P); Vp=P*P-P*np.cos(V); Q=P*P-1
    elif kind=='T': b=np.exp(U); a=V; J=b; P=np.sqrt(a*a+b*b); r=np.sqrt((1-a)**2+b*b)
    else:
        a=.5*np.cos(V); b=.5*np.sin(V)*(1-U)+U; J=.5*np.sin(V)*(1-.5*np.sin(V)); P=np.sqrt(a*a+b*b); r=np.sqrt((1-a)**2+b*b)
        if kind=='Mr': a=1-a; r,P=P,r
    if Vp is None: Vp=(a-1)*a+b*b; Q=a*a+b*b-1
    return r,P,b,a,J,Vp,Q
def E(D,s,verbose=False,nt=1.0,na=8):
    ev=Ev(D,s); tot=0; ab=0; mG=9e9; mH=9e9
    for name,kind,gu,gv in cells(nt,na):
        x,wx=pan(gu); y,wy=pan(gv); U,V=np.meshgrid(x,y,indexing='ij'); r,P,b,a,J,Vp,Q=geo(kind,U,V); lam,G,H=ev(r,P,b,a,Vp,Q)
        f=lam*b**(D['s1']-1)*J; I=(f*wx[:,None]*wy).sum(); A=(abs(f)*wx[:,None]*wy).sum(); tot+=I; ab+=A
        if verbose: print('  cell %-3s int %.6f  int|.| %.6f  minG>0 %s minH>0 %s max|f| %.3g'%(name,I,A,(G>0).all(),(H>0).all(),abs(f).max()))
    return tot,ab
if __name__=='__main__':
    for fn in sys.argv[1:]:
        D=load(fn); print(fn.split('/')[-1],'s1',D['s1'],'e',D['e'],'sm',D['sm'],'hm',D['hm'],'mode',D['mode'])
        for i,z in enumerate((-1,0,1)):
            s=D['sm']+z*D['hm']; t=E(D,s,i==1); print('  s=%.5f E=%.6f int|lam|=%.6f'%((s,)+t), ' coarser check %.6f'%E(D,s,False,2.0,4)[0])
