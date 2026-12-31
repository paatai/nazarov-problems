# Curated by Paata Ivanisvili
# two-constant class: A = K0 + (1/2)(k(y)+k(z))|y|^dd|z|^dd D^(-2Q), Q = 2-s, dd = 1-s, k = sum C_i(|y-a_i|^2+tau_i)^(-Q); constants c = int phi_x dm, c' = int psi dm, psi=|z|^dd X_z^(-Q)
# S1 = 2A s1 - g0 - k11 phi - k12 psi >= 0 ; S2 = 2A s2 - k# - k21 phi - k22 psi >= 0 ; matrix kappa-A(si,sj) positive
from dual import *
import qf
def dst(Y,a): return X_(Y) if a==1 else W_(Y) if a==0 else (x1(Y)+1-a)**2+Y[:,2]
class PT:
    def __init__(o,s,Ck): o.s=s;o.p=(s+1)/2;o.q=(3-s)/2;o.e=(3*s-4)/2;o.Q=2-s;o.d=1-s;o.Ck=Ck
def kf(P,Y): return sum(C*(dst(Y,a)+t)**-P.Q for C,a,t in P.Ck)
def ksh(P,Y): X=X_(Y);W=W_(Y); return W**((P.e-2)/2+P.Q)*sum(C*((X if a==1 else np.ones_like(X) if a==0 else 1-2*a*(x1(Y)+1)+a*a*W)+t*W)**-P.Q for C,a,t in P.Ck)
def g0f(P,Y): return (P.s-1)*np.expm1(.5*P.e*lW(Y))*X_(Y)**-P.p
def psi(P,Y): return W_(Y)**(P.d/2)*X_(Y)**-P.Q
def KT(P,Y,Z):
    p,q=P.p,P.q; X=X_(Y);T=X_(Z);fy=X**-p;fz=T**-p;D=D2(Y,Z);Dq=D**-q; wy=W_(Y)**(P.d/2);wz=W_(Z)**(P.d/2)
    return .25*(fy[:,None]-fz[None])*(X[:,None]-T[None])*Dq/D+(p/(4*q))*(fy[:,None]+fz[None])*Dq-((1-q)/(2*q))*(np.outer(fy,T**-q)+np.outer(X**-q,fz))+.5*(kf(P,Y)[:,None]+kf(P,Z)[None])*wy[:,None]*wz[None]*D**-P.Q
def tK(P,Y,T):
    q,p=P.q,P.p;X=X_(Y);a=(X+T)**-q;I=(T**(q-1)*(X**-q-a)-T*X**-p*(T**-q-a))/(2*q); u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; kt=sum(C*((1-a_)**2+tau+t)**-P.Q for C,a_,t in P.Ck); f=(1+tau)**(P.d/2)
    F=(X[:,None]+tau[None])**-P.Q; return I+.5*W_(Y)**(P.d/2)*(kf(P,Y)*(F*(f*dt)[None]).sum(1)+(F*(kt*f*dt)[None]).sum(1))
def tE(P,T):
    q=P.q;u=(GX+1)/2;w=GW/2;tau=T*u**3;dt=3*T*u*u*w; kt=sum(C*((1-a_)**2+tau+t)**-P.Q for C,a_,t in P.Ck); f=(1+tau)**(P.d/2); F=(tau[:,None]+tau[None])**-P.Q; return (3-2**(2-q))/(2*q*(1-q))+((kt*f*dt)[:,None]*(f*dt)[None]*F).sum()
class Dic2:   # spline rays; the tail at 0 has the exponent a2 = 2+s/2 ; s-scaling of the weights: |z|^(1/2 (s-sm)) for |z|<1 (exponent a2), |z|^(-(s-sm)) for |z|>1
    def __init__(o,sm,rx,r0,tx=-6.,oz=-5.,dt=.45,dta=1.8,r=.6,Kt=50):
        o.sm=sm;o.T=round(np.exp(2*tx),9);Z=[];nat=[];rows=[];cols=[];vals=[];k=0;nz=0;o.lab=[]
        for c,L in ((1,rx),(0,r0)):
            for a,De_,tl,th in L:
                D=min(dt,min(a,1-a)*pi/dta);ts=np.arange(tl+D/2,th+1e-9,D);Z.append(pol(float(c),ts,a));nt=(np.exp(2*ts) if c==1 else np.exp((3-sm)*ts))*D;nat.append(nt)
                for ce in np.arange(tl,th+De_*1.01,De_):
                    v=bs((ts-ce)/De_);m=np.nonzero(v>0)[0]
                    if len(m)==0: continue
                    rows+=list(nz+m);cols+=[k]*len(m);vals+=list(v[m]);k+=1;o.lab.append((c,a,ce))
                nz+=len(ts)
        Z=np.concatenate(Z);o.ng=len(Z);rd=lambda v:np.array([float('%.6g'%x) for x in v]);Z[:,1]=rd(Z[:,1]);Z[:,2]=rd(Z[:,2]);o.nat=np.concatenate(nat);o.C=sp_.csr_matrix((vals,(rows,cols)),shape=(o.ng,k));o.n=k+2
        o.h0=round(np.exp(oz),6);o.r=r;hk=o.h0*r**np.arange(Kt);o.Z=np.concatenate([Z,np.stack([0*hk,0*hk,hk**2],1)]);o.Kt=Kt
    def B(o,s):
        ng=o.ng;Z=o.Z[:ng];W=W_(Z);sc=o.nat*np.where(Z[:,0]==1,1.,np.where(W<1,W**(-.25*(s-o.sm)),W**(-.5*(s-o.sm))));hk=o.h0*o.r**np.arange(o.Kt);a2=2-s/2
        top=sp_.hstack([sp_.csr_matrix((ng,1)),sp_.diags(sc) @ o.C,sp_.csr_matrix((ng,1))]);bot=sp_.csr_matrix((hk**a2,(np.arange(o.Kt),np.full(o.Kt,o.n-1))),shape=(o.Kt,o.n));return sp_.csr_matrix(sp_.vstack([top,bot]))
class M2:
    def __init__(o,P,Dc,Y):
        o.P,o.Dc,o.Y=P,Dc,Y;B=Dc.B(P.s);BT=B.T.tocsr();Z=Dc.Z;T=Dc.T;AB=np.zeros((len(Z),Dc.n))
        for i in range(0,len(Z),1500): AB[i:i+1500]=(BT @ KT(P,Z[i:i+1500],Z).T).T
        AZ=BT @ AB;tz=BT @ tK(P,Z,T);AZ[0,:]+=tz;AZ[:,0]+=tz;AZ[0,0]+=tE(P,T);o.A=(AZ+AZ.T)/2;G=np.zeros((len(Y),Dc.n))
        for i in range(0,len(Y),1500): G[i:i+1500]=(BT @ KT(P,Y[i:i+1500],Z).T).T
        G[:,0]+=tK(P,Y,T);X=X_(Y);W=W_(Y);w=W/(1+W);o.N=[X**P.q*w**((P.s-1)/2),X**P.q*w**(P.s/4)]; o.G=2*G; o.g=[g0f(P,Y),ksh(P,Y)];o.f=X**-P.q/(2*P.q);o.ps=psi(P,Y)
def solve2(Ms,main,mu,it=10,start=8,lam=1e-4,lams=(-1.,0.,1.),verb=False,tv=1e-5):
    n=Ms[0].Dc.n;ny=len(Ms[0].Y);act=[[np.zeros(ny,bool) for i in range(2)] for q in Ms]
    for a in act:
        for b in a: b[::start]=True
    Q=Ms[main];d=1/np.sqrt(np.diag(Q.A));L=np.linalg.cholesky(Q.A*d[:,None]*d[None]+1e-10*np.eye(n)); nv=2*n+5;lams=list(lams)   # w1,w2 (scaled), k11,k12,k21,k22, t
    for k in range(it):
        rows=[];rhs=[]
        for q,a in zip(Ms,act):
            for i in range(2):
                m=a[i];N=q.N[i][m];R=np.zeros((m.sum(),nv));R[:,i*n:(i+1)*n]=-(q.G[m]*d[None])*N[:,None];R[:,2*n+2*i]=q.f[m]*N;R[:,2*n+2*i+1]=q.ps[m]*N;rows.append(R);rhs.append(-q.g[i][m]*N-mu[i])
        A1=np.vstack(rows);b1=np.concatenate(rhs);cones=[clarabel.NonnegativeConeT(len(b1))]
        So=[];bo=[]
        for l in lams: # |L'(w1+l w2)|^2 <= v = k11+l(k12+k21)+l^2 k22-t(1+.0 l^2): (v+1, v-1, 2u) in SOC
            vv=np.zeros(nv);vv[2*n]=1;vv[2*n+1]=vv[2*n+2]=l;vv[2*n+3]=l*l;vv[2*n+4]=-1;R=np.zeros((n+2,nv));R[0]=-vv;R[1]=-vv;R[2:,:n]=-2*L.T;R[2:,n:2*n]=-2*l*L.T;So.append(R);bo.append(np.concatenate([[1.,-1.],np.zeros(n)]));cones.append(clarabel.SecondOrderConeT(n+2))
        Pm=np.zeros((nv,nv));Pm[range(2*n),range(2*n)]=2*lam*np.concatenate([d*d,.05*d*d]);c=np.zeros(nv);c[-1]=-1.
        st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=200;R=clarabel.DefaultSolver(sp_.csc_matrix(Pm),c,sp_.csc_matrix(np.vstack([A1]+So)),np.concatenate([b1]+bo),cones,st).solve();x=np.array(R.x);w=[x[:n]*d,x[n:2*n]*d];kap=x[2*n:2*n+4].reshape(2,2)
        Es=[kap-np.array([[w[i] @ q.A @ w[j] for j in range(2)] for i in range(2)]) for q in Ms];sl=[[(q.G @ w[i]-q.g[i]-kap[i,0]*q.f-kap[i,1]*q.ps)*q.N[i] for i in range(2)] for q in Ms];mn=[min(s_[i].min() for s_ in sl) for i in range(2)]
        E=Es[main];off=(E[0,1]+E[1,0])/2;ls=-off/E[1,1] if E[1,1]>0 else 9.;et=E[0,0]-off**2/E[1,1] if E[1,1]>0 else -9
        if verb: print('  it %d rows %d t %.5f Etot %.5f E %s min S %s %s'%(k,len(b1),x[-1],et,np.round([E[0,0],off,E[1,1]],5),np.round(mn,5),R.status),flush=True)
        if all(m>u-2e-4 for m,u in zip(mn,mu)) and et>x[-1]-tv: break
        for a,s_ in zip(act,sl):
            for i in range(2): a[i]|=(s_[i]<mu[i]+1e-5)
        if min(abs(ls-l) for l in lams)>1e-3: lams.append(ls)
    tot=[]
    for E in Es: off=(E[0,1]+E[1,0])/2; tot.append(E[0,0]-off**2/E[1,1] if E[1,1]>0 else -9.)
    return w,kap,tot,mn,Es
if __name__=="__main__":
    sm=float(sys.argv[1]);Ck=eval(sys.argv[2]);A=[.05,.12,.2,.35,.5,.65,.8,.88,.95];De=.7;b=lambda lo,hi:[(a,De,lo,hi) for a in A];Y=fine(k=1.2);t=time.time()
    Dc=Dic2(sm,b(-6.,.4),b(-5.,6.));M=M2(PT(sm,Ck),Dc,Y);print('rings',Dc.ng,'columns',Dc.n,'Y',len(Y),'%.0fs'%(time.time()-t),flush=True)
    w,kap,tot,mn,Es=solve2([M],0,[0.,0.],verb=True);print('Etot',tot,'kap',kap,'max|w|',[np.abs(x[1:-1]).max() for x in w],'tails',[(x[0],x[-1]) for x in w],'%.0fs'%(time.time()-t))
