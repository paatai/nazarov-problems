# Curated by Paata Ivanisvili
# certificates for the two-constant class: nodes 0 < la < lb < infinity of the ratio c'/c ; s in [sm-hw,sm+hw]
from pair import *
def fine2(T0=18,T1=14,Tx=18,k=1.,sh=0.):
    o=[]
    An=((0.,.06),(1.,.06),(.012,.09),(.02,.09),(.03,.1),(.042,.1),(.055,.12),(.07,.13),(.088,.15),(.105,.16),(.125,.2),(.15,.22),(.18,.25),(.215,.27),(.25,.3),(.29,.3),(.33,.3),(.38,.3),(.44,.3),(.5,.3))
    for c,a0,a1 in ((0.,-T0,T1),(1.,-Tx,-.3)):
        for a,dt in An:
            for aa in ((a,1-a) if a not in(0.,1.,.5) else (a,)):
                aa=aa if aa in(0.,1.) else min(max(aa+sh*(.01 if aa<.5 else -.01),.004),.996)
                for t in np.arange(a0+sh*dt,a1,dt*k): o.append((c,np.exp(t)*np.cos(aa*pi),(np.exp(t)*np.sin(aa*pi))**2 if 0<aa<1 else 0.))
    return np.array(o)

def writeB(fn,sm,hw,Ck,Dc,w,kap,g0,g1):
    rw=np.concatenate([[w[0]],Dc.C @ w[1:-1],[w[-1]]]);rd=lambda x:float('%.9g'%x)
    with open(fn,'w') as f:
        f.write('# Curated by Paata Ivanisvili. Lines: sm hw ; gamma0 gamma1 kappa1 kappa2 ; T wT h0 r wa ; number of terms of k, then C a tau ; number of rings, then centre c, dx, b=h^2, weight at s=sm\n')
        f.write('%.6f %.6f\n%.6g %.6g %.9g %.9g\n%.9g %.9g %.9g %.6g %.9g\n%d\n'%(sm,hw,g0,g1,kap[0],kap[1],Dc.T,rw[0],Dc.h0,Dc.r,rw[-1],len(Ck)));f.write(''.join('%.6g %.6g %.6g\n'%tuple(h) for h in Ck));f.write('%d\n'%Dc.ng)
        for i in range(Dc.ng): z=Dc.Z[i];f.write('%d %.6g %.6g %.9g\n'%(int(z[0]),z[1],z[2],rd(rw[1+i]*Dc.nat[i])))
def solve1(Ms,main,g0,g1,quad,lin,notail,it=9,start=6,reg=1e-5,Nk=1,cap=2.):
    # maximize mu: S>=mu*(weight 1) with S=2A s-g0*g-g1*k#-k1 phi-k2 psi ; quad: function(q)->(row for v, needs v-|L's|^2>=m0) ; lin: list per q of (vector in (w,k1,k2), rhs) with vec.x>=rhs
    n=Ms[0].Dc.n;ny=len(Ms[0].Y);act=[np.zeros(ny,bool) for q in Ms]
    for a in act: a[::start]=True
    nv=n+3;d=1/np.sqrt(np.diag(Ms[main].A))
    for k in range(it):
        rows=[];rhs=[]
        for q,a in zip(Ms,act):
            N=q.N[Nk][a];R=np.zeros((a.sum(),nv));R[:,:n]=-(q.G[a]*d[None])*N[:,None];R[:,n]=q.f[a]*N;R[:,n+1]=q.ps[a]*N;R[:,n+2]=1.;rows.append(R);rhs.append(-(g0*q.g[0][a]+g1*q.g[1][a])*N)
        for q in Ms: v,b=lin(q);R=np.zeros((1,nv));R[0,:n]=-v[:n]*d;R[0,n:n+2]=-v[n:];rows.append(R);rhs.append([-b])
        R=np.zeros((1,nv));R[0,n+2]=1.;rows.append(R);rhs.append([cap])
        A1=np.vstack(rows);b1=np.concatenate(rhs);cones=[];Z0=np.zeros((1,nv));bz=np.zeros(0)
        if notail: Z0[0,n-1]=1.;A1=np.vstack([Z0,A1]);b1=np.concatenate([[0.],b1]);cones.append(clarabel.ZeroConeT(1))
        cones.append(clarabel.NonnegativeConeT(len(b1)-(1 if notail else 0)));So=[];bo=[]
        for q in Ms:
            L=np.linalg.cholesky(q.A*d[:,None]*d[None]+1e-10*np.eye(n));v,m0=quad(q);vv=np.zeros(nv);vv[n:n+2]=v;R=np.zeros((n+2,nv));R[0]=-vv;R[1]=-vv;R[2:,:n]=-2*L.T;So.append(R);bo.append(np.concatenate([[1.-m0,-1.-m0],np.zeros(n)]));cones.append(clarabel.SecondOrderConeT(n+2))
        Pm=np.zeros((nv,nv));Pm[range(n),range(n)]=2*reg*d*d;c=np.zeros(nv);c[-1]=-1.;st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=300
        S=clarabel.DefaultSolver(sp_.csc_matrix(Pm),c,sp_.csc_matrix(np.vstack([A1]+So)),np.concatenate([b1]+bo),cones,st).solve();x=np.array(S.x);w=x[:n]*d;kap=x[n:n+2];mu=x[n+2];sl=[(q.G @ w-g0*q.g[0]-g1*q.g[1]-kap[0]*q.f-kap[1]*q.ps)*q.N[Nk] for q in Ms];mn=min(v.min() for v in sl)
        if mn>mu*.9: break
        for a,v in zip(act,sl): a|=(v<mu*1.02)
    return w,kap,mu,mn,str(S.status)
def makeB(sm,hw,Ck,la,lb,mu,tag,k=1.2,ends=True,reg=1e-4):
    A=[.05,.12,.2,.35,.5,.65,.8,.88,.95];De=.7;b=lambda lo,hi:[(a,De,lo,hi) for a in A];Y=fine2(k=k);Dc=Dic2(sm,b(-6.,.4),b(-7.,6.),oz=-7.,Kt=70);t=time.time();Ms=[M2(PT(sm+d_,Ck),Dc,Y) for d_ in ((0.,-hw,hw) if hw>0 else (0.,))];main=len(Ms)-1
    w,kap,F,mn,mats=solveP(Ms,main,la,lb,mu=mu,reg=reg);print(tag,'sm %.4f hw %.4f nodes %.2f %.2f: min F %s M(main) %s kap %s min S %s %.0fs'%(sm,hw,la,lb,np.round(F,5),np.round(mats[main].ravel()[[0,1,3]],4),np.round(kap,4).tolist(),np.round(mn,5),time.time()-t),flush=True)
    writeB('B%s_a.txt'%tag,sm,hw,Ck,Dc,w[0],kap[0],1.,la);writeB('B%s_b.txt'%tag,sm,hw,Ck,Dc,w[1],kap[1],1.,lb)
    if ends:
        q0=lambda q:(np.array([1.,0.]),.01);l0=lambda q:(np.concatenate([-(q.A @ w[0]),[.5,.5*la]]),-.5*kap[0][0]+1e-4)
        W0,k0,m0,n0,st=solve1(Ms,main,1.,0.,q0,l0,True,Nk=0);print('   node 0: mu %.4f min S %.4f kap %s M00 %.4f %s %.0fs'%(m0,n0,np.round(k0,4),k0[0]-W0 @ Ms[main].A @ W0,st,time.time()-t),flush=True)
        qi=lambda q:(np.array([0.,1.]),.01);li=lambda q:(np.concatenate([-(q.A @ w[1]),[.5,.5*lb]]),-.5*kap[1][1]+1e-4)
        Wi,ki,mi,ni,st=solve1(Ms,main,0.,1.,qi,li,False,Nk=1);print('   node inf: mu %.4f min S %.4f kap %s Mii %.4f %s %.0fs'%(mi,ni,np.round(ki,4),ki[1]-Wi @ Ms[main].A @ Wi,st,time.time()-t),flush=True)
        W0[-1]=0.;writeB('B%s_0.txt'%tag,sm,hw,Ck,Dc,W0,k0,1.,0.);writeB('B%s_i.txt'%tag,sm,hw,Ck,Dc,Wi,ki,0.,1.)
    return Dc,Ms,w,kap
def checkB(tag,sm,hw,nodes='ab',k=.9):
    sys.path.insert(0,'/tmp/vb');from cmpB import EvB
    for sh in (.37,-.45):
        Y=fine2(k=k,sh=sh)
        for nd in nodes:
            r=[]
            for d_ in (-hw,-hw/2,0.,hw/2,hw): e=EvB('B%s_%s.txt'%(tag,nd),sm+d_);v=np.concatenate([e.S(Y[i:i+1500]) for i in range(0,len(Y),1500)]);i=np.argmin(v);r.append((round(float(v[i]),5),int(Y[i,0]),float('%.3g'%Y[i,1]),float('%.3g'%Y[i,2])))
            print('   check node',nd,'shift',sh,r,flush=True)
if __name__=="__main__":
    sm,hw=float(sys.argv[1]),float(sys.argv[2]);Ck=eval(sys.argv[3]);la,lb=float(sys.argv[4]),float(sys.argv[5]);mu=eval(sys.argv[6]);makeB(sm,hw,Ck,la,lb,mu,sys.argv[7],k=float(sys.argv[8]) if len(sys.argv)>8 else 1.);checkB(sys.argv[7],sm,hw)
