# Curated by Paata Ivanisvili
from spd import *
def solve_d(Ms,mu,lam=1e-4,it=10,start=8,verb=False,main=0):
    # like solve_ex, returns also the dual measure
    n=Ms[0].Dc.n; ny=len(Ms[0].Y); act=[np.zeros(ny,bool) for q in Ms]
    for a in act: a[::start]=True
    Q=Ms[main];d=1/np.sqrt(np.diag(Q.AZ));PP=np.zeros((n+1,n+1));PP[:n,:n]=2*Q.AZ*d[:,None]*d[None]+1e-10*np.eye(n)+np.diag(2*lam*d*d);c=np.zeros(n+1);c[n]=-1
    for k in range(it):
        M=np.vstack([np.hstack([-q.G[a]*d[None],q.f[a][:,None]]) for q,a in zip(Ms,act)]);b=np.concatenate([-q.g[a]-mu for q,a in zip(Ms,act)]); s=clarabel.DefaultSettings();s.verbose=False;s.max_iter=300
        R=clarabel.DefaultSolver(sp_.triu(sp_.csc_matrix(PP)).tocsc(),c,sp_.csc_matrix(M),b,[clarabel.NonnegativeConeT(len(b))],s).solve();x=np.array(R.x);w=x[:n]*d;kap=x[n]; sl=[q.G @ w-q.g-kap*q.f for q in Ms]; mn=min(v.min() for v in sl)
        if mn>mu-2e-4: break
        for a,v in zip(act,sl): a|=(v<mu+1e-5)
    z=np.array(R.z); u=[]; j=0
    for q,a in zip(Ms,act): v=np.zeros(ny); v[a]=z[j:j+a.sum()]; j+=a.sum(); u.append(v*q.f)
    return w,kap,[kap-w @ q.AZ @ w for q in Ms],mn,u
def report(Y,u):
    al0=np.where(Y[:,0]==0,np.arctan2(np.sqrt(Y[:,2]),Y[:,1]),np.arctan2(np.sqrt(Y[:,2]),Y[:,1]+1))/pi; X=np.sqrt(X_(Y));W=np.sqrt(W_(Y)); ax=np.arctan2(np.sqrt(Y[:,2]),x1(Y))/pi
    seg=(al0<.2)&(ax>.8); neg=(al0>.8); pos=(ax<.2)
    for nm,k in (('segment 0-x, near axis',seg),('negative axis',neg),('axis beyond x',pos),('rest',~(seg|neg|pos))):
        print('   %-24s u %.3f'%(nm,u[k].sum()),'by angle to the axis:',[ (round(float(b),3),round(float(u[k&(np.minimum(np.minimum(al0,1-al0),np.minimum(ax,1-ax))<=b+1e-6)&(np.minimum(np.minimum(al0,1-al0),np.minimum(ax,1-ax))>a+1e-6)].sum()),3)) for a,b in ((-1,1e-5),(1e-5,.02),(.02,.04),(.04,.06),(.06,.1),(.1,.2),(.2,.5))])
    k=X<np.exp(-3); print('   X-end (rho<e^-3) %.3f, 0-end (|y|<e^-3) %.3f, |y|>e^4 %.3f'%(u[k].sum(),u[W<np.exp(-3)].sum(),u[W>np.exp(4)].sum()))
if __name__=="__main__":
    sm=1.35;CH,tH=.053,1.4; Y=fine(); A=[.025,.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.95,.975]
    for name,rx,r0,kw in (('base',[(a,.5,-3.,.4) for a in A],[(a,.5,-4.,6.5) for a in A],{}),('tx -6',[(a,.5,-6.,.4) for a in A],[(a,.5,-4.,6.5) for a in A],dict(tx=-6.)),('oz -7',[(a,.5,-3.,.4) for a in A],[(a,.5,-7.,6.5) for a in A],dict(oz=-7.)),('zt 9',[(a,.5,-3.,.4) for a in A],[(a,.5,-4.,9.) for a in A],{}),('De .35',[(a,.35,-3.,.4) for a in A],[(a,.35,-4.,6.5) for a in A],{})):
        t=time.time(); Dc=DicS(sm,rx,r0,**kw); Ms=[Mat(Par(sm,CH,tH),Dc,Y)]; w,kap,E,mn,u=solve_d(Ms,0.); print(name,'rings',Dc.ng,'columns',Dc.n,'E %.5f kap %.4f min S %.1e %.0fs'%(E[0],kap,mn,time.time()-t),flush=True); report(Y,u[0])
