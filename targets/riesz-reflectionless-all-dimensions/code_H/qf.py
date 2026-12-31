# Curated by Paata Ivanisvili
# final design: p+q=2.  K0(y,z) = (f_y-f_z)(X-T)D^{-2q-2}/4 + (p/4q)(f_y+f_z)D^{-2q} - ((1-q)/2q)(f_y T^-q + f_z X^-q);  closed form tail at x
import numpy as np, scipy.sparse as sp_, clarabel, time, sys
pi=np.pi
class Par:
    def __init__(o,s,CH,tH): o.s=s;o.p=(s+1)/2;o.q=(3-s)/2;o.e=(3*s-4)/2;o.CH=CH;o.tH=tH
# points (c, dx, b): first coordinate c+dx with c in {0,1}, b = square of the distance to the axis
def X_(Y): return np.where(Y[:,0]==1,Y[:,1]**2,(Y[:,1]-1)**2)+Y[:,2]
def W_(Y): return np.where(Y[:,0]==0,Y[:,1]**2,(Y[:,1]+1)**2)+Y[:,2]
def x1(Y): return Y[:,1]+Y[:,0]-1
def D2(Y,Z): return (x1(Y)[:,None]-x1(Z)[None])**2+Y[:,2][:,None]+Z[:,2][None]
def lW(Y): d=2*x1(Y)+X_(Y); m=np.abs(d)<.5; return np.where(m,np.log1p(np.where(m,d,0)),np.log(W_(Y)))
def Hf(P,Y): return P.CH*(X_(Y)+P.tH)**-P.q
def gf(P,Y): X=X_(Y);W=W_(Y); return (P.s-1)*np.expm1(.5*P.e*lW(Y))*X**-P.p+P.CH*W**(-P.s/4)*(X+P.tH*W)**-P.q
def ph(P,Y): return X_(Y)**-P.q/(2*P.q)
def Nm(P,Y): return X_(Y)**P.q*(W_(Y)/(1+W_(Y)))**(P.s/4)
def K(P,Y,Z):
    p,q=P.p,P.q; X=X_(Y);T=X_(Z);fy=X**-p;fz=T**-p;D=D2(Y,Z);Dq=D**-q
    return .25*(fy[:,None]-fz[None])*(X[:,None]-T[None])*Dq/D+((p/(4*q))*(fy[:,None]+fz[None])+(Hf(P,Y)[:,None]+Hf(P,Z)[None])/(4*q))*Dq-((1-q)/(2*q))*(np.outer(fy,T**-q)+np.outer(X**-q,fz))
GX,GW=np.polynomial.legendre.leggauss(16)
def tailK(P,Y,T):
    q,p=P.q,P.p; X=X_(Y); a=(X+T)**-q; I=(T**(q-1)*(X**-q-a)-T*X**-p*(T**-q-a))/(2*q); J=((X+T)**(1-q)-X**(1-q))/(1-q)
    # H part: int_0^T (H(y)+H(tau))/(4q) (X+tau)^-q dtau, H(tau)=CH(tau+tH)^-q ; T small: Gauss in u, tau=T u^3
    u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; return I+(Hf(P,Y)*J+((P.CH*(tau+P.tH)**-q*dt)[None]*(X[:,None]+tau[None])**-q).sum(1))/(4*q)
def tailE(P,T):
    q=P.q; u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; return (3-2**(2-q))/(2*q*(1-q))+(P.CH*(tau[:,None]+P.tH)**-q*dt[:,None]*dt[None]*(tau[:,None]+tau[None])**-q).sum()/(2*q)
def pol(c,ts,a): return np.array([(c,np.exp(t)*np.cos(a*pi),(np.exp(t)*np.sin(a*pi))**2) for t in ts]).reshape(-1,3)
def ygr(dt=.35,T0=18,T1=14,Tx=18,na=23):
    th=np.linspace(0,1,na); th=th-np.sin(2*pi*th)/(2*pi)*.6; o=[]
    for c,ts in ((0.,np.arange(-T0,T1,dt)),(1.,np.arange(-Tx,-.3,dt))):
        for t in ts: o+=[(c,np.exp(t)*np.cos(a*pi),(np.exp(t)*np.sin(a*pi))**2 if 1e-9<a<1-1e-9 else 0.) for a in th]
    return np.array(o)
A9=[.06,.12,.2,.35,.5,.65,.8,.88,.94]
class Dic:   # rings (independent of s) ; weights scale with s
    def __init__(o,sm,tx=-3.,oz=-4.,zt=6.5,dt=.6,dta=1.2,xt=-.3,xa=A9,za=A9,h0=None,r=.6,Kt=70):
        D=lambda a:min(dt,min(a,1-a)*pi/dta); Z=[];lab=[]; o.sm=sm;o.T=round(np.exp(2*tx),6)
        for a in xa:
            ts=np.arange(tx+D(a)/2,xt+1e-9,D(a)); Z.append(pol(1.,ts,a)); lab+=[(1,a,t,D(a)) for t in ts]
        for a in za:
            ts=np.arange(oz+D(a)/2,zt+1e-9,D(a)); Z.append(pol(0.,ts,a)); lab+=[(0,a,t,D(a)) for t in ts]
        Z=np.concatenate(Z); o.ng=len(Z); rd=lambda v:np.array([float('%.6g'%x) for x in v]); Z[:,1]=rd(Z[:,1]); Z[:,2]=rd(Z[:,2]); o.lab=lab
        o.h0=h0 or round(np.exp(oz),6); o.r=r; hk=o.h0*r**np.arange(Kt); o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]); o.Kt=Kt; o.nat=np.array([ (np.exp(2*t) if c==1 else np.exp((3-1.5*sm)*t if t<0 else (3-sm)*t))*d for c,a,t,d in lab]); o.n=o.ng+3
    def B(o,s):
        ng=o.ng; Z=o.Z[:ng]; W=W_(Z); sc=np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.75*(s-o.sm)),W**(-.5*(s-o.sm)))); hk=o.h0*o.r**np.arange(o.Kt); a0=3-1.5*s; ld=-np.log(o.r)
        w=np.concatenate([o.nat*sc,hk**a0*ld,hk**(a0+.5)*ld]); rows=np.concatenate([np.arange(ng),ng+np.arange(o.Kt),ng+np.arange(o.Kt)]); cols=np.concatenate([1+np.arange(ng),np.full(o.Kt,ng+1),np.full(o.Kt,ng+2)]); return sp_.csr_matrix((w,(rows,cols)),shape=(len(o.Z),o.n))
class Mat:
    def __init__(o,P,Dc,Y):
        o.P,o.Dc,o.Y=P,Dc,Y; B=Dc.B(P.s);BT=B.T.tocsr();Z=Dc.Z;T=Dc.T; AZ=BT @ (BT @ K(P,Z,Z).T).T; tz=BT @ tailK(P,Z,T); AZ[0,:]+=tz;AZ[:,0]+=tz;AZ[0,0]+=tailE(P,T); o.AZ=(AZ+AZ.T)/2; o.G,o.g,o.f=o.at(Y)
    def at(o,Y):
        P=o.P;BT=o.Dc.B(P.s).T.tocsr();G=np.zeros((len(Y),o.Dc.n)); N=Nm(P,Y)
        for i in range(0,len(Y),1500): G[i:i+1500]=(BT @ K(P,Y[i:i+1500],o.Dc.Z).T).T
        G[:,0]+=tailK(P,Y,o.Dc.T); return 2*G*N[:,None],gf(P,Y)*N,ph(P,Y)*N
def solve(Ms,main,mu,lam=1e-3,reg=1e-10):
    # minimize sig'A sig - kap (+ ridge), subject to normalized S >= mu for all s in the list
    Q=Ms[main];n=Q.Dc.n;d=1/np.sqrt(np.diag(Q.AZ));PP=np.zeros((n+1,n+1));PP[:n,:n]=2*Q.AZ*d[:,None]*d[None]+reg*np.eye(n)+np.diag(2*lam*d*d);c=np.zeros(n+1);c[n]=-1
    M=np.vstack([np.hstack([-q.G*d[None],q.f[:,None]]) for q in Ms]);b=np.concatenate([-q.g-mu for q in Ms]); s=clarabel.DefaultSettings();s.verbose=False;s.max_iter=300
    R=clarabel.DefaultSolver(sp_.triu(sp_.csc_matrix(PP)).tocsc(),c,sp_.csc_matrix(M),b,[clarabel.NonnegativeConeT(len(b))],s).solve();x=np.array(R.x);w=x[:n]*d;kap=x[n]; return w,kap,[kap-w @ q.AZ @ w for q in Ms],str(R.status)
if __name__=="__main__":
    s=1.35; P=Par(s,.05,1.5); Dc=Dic(s); Y=ygr(); t=time.time(); M=Mat(P,Dc,Y); print('rings',Dc.ng,'+ tail; Y',len(Y),'%.0fs'%(time.time()-t),flush=True)
    for mu in (0.,.0005,.001,.002):
        w,kap,E,st=solve([M],0,mu); print('mu %.4f E %.5f kap %.4f %s max|w| %.2f'%(mu,E[0],kap,st,np.abs(w[1:]).max()),'tail w %.4f'%w[0],'min norm. S %.5f'%(M.G @ w-M.g-kap*M.f).min(),'%.0fs'%(time.time()-t),flush=True)
