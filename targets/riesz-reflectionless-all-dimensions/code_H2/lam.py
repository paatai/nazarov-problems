# Curated by Paata Ivanisvili
# for each ratio lam = c'/c: maximize k1+lam k2-A[sigma] subject to 2A sigma-g0-lam k#-k1 phi-k2 psi >= 0
from two import *
def solveL(M,lam,mu=0.,it=9,start=6,reg=1e-4,inf=False,extra=None):
    n=M.Dc.n;Y=M.Y;ny=len(Y);d=1/np.sqrt(np.diag(M.A));act=np.zeros(ny,bool);act[::start]=True;g=M.g[1] if inf else M.g[0]+lam*M.g[1];N=M.N[1]
    P=np.zeros((n+2,n+2));P[:n,:n]=2*M.A*d[:,None]*d[None]+1e-10*np.eye(n)+np.diag(2*reg*d*d);c=np.zeros(n+2);c[n]=-(0. if inf else 1.);c[n+1]=-(1. if inf else lam)
    for k in range(it):
        a=act;R=np.hstack([-(M.G[a]*d[None])*N[a][:,None],(M.f[a]*N[a])[:,None],(M.ps[a]*N[a])[:,None]]);b=-g[a]*N[a]-mu;st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=300
        S=clarabel.DefaultSolver(sp_.triu(sp_.csc_matrix(P)).tocsc(),c,sp_.csc_matrix(R),b,[clarabel.NonnegativeConeT(len(b))],st).solve();x=np.array(S.x);w=x[:n]*d;kap=x[n:];sl=(M.G @ w-g-kap[0]*M.f-kap[1]*M.ps)*N
        if sl.min()>mu-2e-4: break
        act|=(sl<mu+1e-5)
    z=np.zeros(ny);z[act]=np.array(S.z)*N[act];E=(0. if inf else kap[0])+(1. if inf else lam)*kap[1]-w @ M.A @ w;return w,kap,E,sl.min(),z,str(S.status)
if __name__=="__main__":
    from ubtwo import ubt
    sm=float(sys.argv[1]);Ck=eval(sys.argv[2]);A=[.05,.12,.2,.35,.5,.65,.8,.88,.95];De=.7;b=lambda lo,hi:[(a,De,lo,hi) for a in A];Y=fine(k=1.5);Dc=Dic2(sm,b(-6.,.4),b(-7.,6.),oz=-7.);P=PT(sm,Ck);M=M2(P,Dc,Y);print('rings',Dc.ng,'col',Dc.n)
    B=Dc.B(sm);Z=Dc.Z;T=Dc.T;u=(GX+1)/2;wq=GW/2;tau=T*u**12;dt=12*T*u**11*wq;Zt=np.stack([np.ones_like(tau),0*tau,tau],1)
    def I(f): v=B.T @ f(P,Z);v[0]+=f(P,Zt) @ dt;return v
    c1=I(lambda P,Y:X_(Y)**-P.q/(2*P.q));c2=I(psi);g=I(g0f);k=I(ksh);Ai=np.linalg.inv(M.A+1e-13*np.diag(np.diag(M.A)))
    for lam in (0.,.5,.9,1.2,1.4,1.7,2.2,3.5,8.):
        t=time.time();w,kap,E,mn,z,st=solveL(M,lam)
        # upper bound: min A[m]-(g+lam k).m , c1.m=1, c2.m=lam
        h=(g+lam*k);C=np.stack([c1,c2]);G=C @ Ai @ C.T;r=np.array([1.,lam])-.5*C @ Ai @ h;mu=np.linalg.solve(G,r);m=Ai @ (.5*h+C.T @ mu);U=m @ M.A @ m-h @ m
        print('lam %.2f LB %.5f UB %.5f kap %s min S %.1e %s %.0fs'%(lam,E,U,np.round(kap,4),mn,st,time.time()-t),flush=True)
    w,kap,E,mn,z,st=solveL(M,0.,inf=True);print('lam inf: k2-A %.5f'%E,kap,mn)
