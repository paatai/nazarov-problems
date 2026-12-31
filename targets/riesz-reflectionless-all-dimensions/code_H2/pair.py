# Curated by Paata Ivanisvili
# pair of nodes la<lb for the ratio c'/c :  Sa = 2A sa-g0-la k#-ka1 phi-ka2 psi >= mu, Sb analogous ; quadratic form in (al,be), c=al+be, c'=la al+lb be
from two import *
def solveP(Ms,main,la,lb,mu=(0.,0.),it=9,start=6,reg=1e-4,dirs=((1.,0.),(.5,.5),(0.,1.),(.75,.25),(.25,.75)),verb=False,Emain=None):
    n=Ms[0].Dc.n;ny=len(Ms[0].Y);act=[[np.zeros(ny,bool) for i in range(2)] for q in Ms];dirs=list(dirs);ls=(la,lb)
    for a in act:
        for b in a: b[::start]=True
    Q=Ms[main];d=1/np.sqrt(np.diag(Q.A));L=np.linalg.cholesky(Q.A*d[:,None]*d[None]+1e-10*np.eye(n));nv=2*n+5
    for k in range(it):
        rows=[];rhs=[]
        for q,a in zip(Ms,act):
            for i in range(2):
                m=a[i];N=q.N[1][m];R=np.zeros((m.sum(),nv));R[:,i*n:(i+1)*n]=-(q.G[m]*d[None])*N[:,None];R[:,2*n+2*i]=q.f[m]*N;R[:,2*n+2*i+1]=q.ps[m]*N;rows.append(R);rhs.append(-(q.g[0][m]+ls[i]*q.g[1][m])*N-mu[i])
        A1=np.vstack(rows);b1=np.concatenate(rhs);cones=[clarabel.NonnegativeConeT(len(b1))];So=[];bo=[]
        for al,be in dirs:
            c1=al+be;c2=la*al+lb*be;vv=np.zeros(nv);vv[2*n]=al*c1;vv[2*n+1]=al*c2;vv[2*n+2]=be*c1;vv[2*n+3]=be*c2;vv[2*n+4]=-c1*c1;R=np.zeros((n+2,nv));R[0]=-vv;R[1]=-vv;R[2:,:n]=-2*al*L.T;R[2:,n:2*n]=-2*be*L.T;So.append(R);bo.append(np.concatenate([[1.,-1.],np.zeros(n)]));cones.append(clarabel.SecondOrderConeT(n+2))
        Pm=np.zeros((nv,nv));Pm[range(2*n),range(2*n)]=2*reg*np.concatenate([d*d,d*d]);c=np.zeros(nv);c[-1]=-1.;st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=300
        R=clarabel.DefaultSolver(sp_.csc_matrix(Pm),c,sp_.csc_matrix(np.vstack([A1]+So)),np.concatenate([b1]+bo),cones,st).solve();x=np.array(R.x);w=[x[:n]*d,x[n:2*n]*d];kap=x[2*n:2*n+4].reshape(2,2)
        def mat(q): A=[[w[i] @ q.A @ w[j] for j in range(2)] for i in range(2)];return np.array([[kap[0,0]+la*kap[0,1]-A[0][0],.5*(kap[0,0]+lb*kap[0,1]+kap[1,0]+la*kap[1,1])-A[0][1]],[0.,kap[1,0]+lb*kap[1,1]-A[1][1]]])
        mats=[mat(q) for q in Ms];ts=np.linspace(0,1,201);Fs=[(1-ts)**2*m[0,0]+2*ts*(1-ts)*m[0,1]+ts**2*m[1,1] for m in mats];sl=[[(q.G @ w[i]-q.g[0]-ls[i]*q.g[1]-kap[i,0]*q.f-kap[i,1]*q.ps)*q.N[1] for i in range(2)] for q in Ms];mn=[min(s_[i].min() for s_ in sl) for i in range(2)];j=np.argmin(Fs[main]);tm=ts[j]
        if verb: print('  it %d rows %d t %.5f minF %s at %.2f M %s min S %s %s'%(k,len(b1),x[-1],np.round([f.min() for f in Fs],5),tm,np.round(mats[main].ravel()[[0,1,3]],4),np.round(mn,5),R.status),flush=True)
        if all(m>u-1.5e-4 for m,u in zip(mn,mu)) and Fs[main].min()>x[-1]-5e-5: break
        for a,s_ in zip(act,sl):
            for i in range(2): a[i]|=(s_[i]<mu[i]+2e-5)
        if min(abs(tm-dd[1]) for dd in dirs)>.02: dirs.append((1-tm,tm))
    return w,kap,[f.min() for f in Fs],mn,mats
if __name__=="__main__":
    sm=float(sys.argv[1]);Ck=eval(sys.argv[2]);A=[.05,.12,.2,.35,.5,.65,.8,.88,.95];De=.7;b=lambda lo,hi:[(a,De,lo,hi) for a in A];Y=fine(k=1.4);Dc=Dic2(sm,b(-6.,.4),b(-7.,6.),oz=-7.);P=PT(sm,Ck);M=M2(P,Dc,Y);print('rings',Dc.ng,'col',Dc.n)
    for la,lb in ((1.2,1.6),(1.,1.8),(.8,2.2),(.5,3.)):
        t=time.time();w,kap,F,mn,ms=solveP([M],0,la,lb);print('nodes',la,lb,'min F %.5f'%F[0],'M',np.round(ms[0].ravel()[[0,1,3]],4),'kap',np.round(kap,4).tolist(),'min S',np.round(mn,5),'%.0fs'%(time.time()-t),flush=True)
