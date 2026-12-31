# Curated by Paata Ivanisvili
# exchange method on a fine grid (dense near the axis)
from mkcert import *
def fine(T0=18,T1=14,Tx=18,k=1.):
    o=[]
    for c,a0,a1 in ((0.,-T0,T1),(1.,-Tx,-.3)):
        for a,dt in ((0.,.06),(1.,.06),(.015,.08),(.985,.08),(.03,.1),(.97,.1),(.05,.12),(.95,.12),(.08,.15),(.92,.15),(.12,.2),(.88,.2),(.17,.25),(.83,.25),(.24,.3),(.76,.3),(.32,.3),(.68,.3),(.41,.3),(.59,.3),(.5,.3)):
            for t in np.arange(a0,a1,dt*k): o.append((c,np.exp(t)*np.cos(a*pi),(np.exp(t)*np.sin(a*pi))**2 if 0<a<1 else 0.))
    return np.array(o)
def solve_ex(Ms,main,mu,lam=1e-3,it=12,start=8,verb=True):
    n=Ms[0].Dc.n; ny=len(Ms[0].Y); act=[np.zeros(ny,bool) for q in Ms]; 
    for a in act: a[::start]=True
    Q=Ms[main];d=1/np.sqrt(np.diag(Q.AZ));PP=np.zeros((n+1,n+1));PP[:n,:n]=2*Q.AZ*d[:,None]*d[None]+1e-10*np.eye(n)+np.diag(2*lam*d*d);c=np.zeros(n+1);c[n]=-1
    for k in range(it):
        t=time.time(); M=np.vstack([np.hstack([-q.G[a]*d[None],q.f[a][:,None]]) for q,a in zip(Ms,act)]);b=np.concatenate([-q.g[a]-mu for q,a in zip(Ms,act)]); s=clarabel.DefaultSettings();s.verbose=False;s.max_iter=300
        R=clarabel.DefaultSolver(sp_.triu(sp_.csc_matrix(PP)).tocsc(),c,sp_.csc_matrix(M),b,[clarabel.NonnegativeConeT(len(b))],s).solve();x=np.array(R.x);w=x[:n]*d;kap=x[n]; sl=[q.G @ w-q.g-kap*q.f for q in Ms]; mn=min(v.min() for v in sl)
        if verb: print('   it %d rows %d min S %.5f E %s kap %.5f %s %.0fs'%(k,len(b),mn,np.round([kap-w @ q.AZ @ w for q in Ms],5),kap,R.status,time.time()-t),flush=True)
        if mn>mu*.5: break
        for a,v in zip(act,sl): a|=(v<mu*.98)
    return w,kap,[kap-w @ q.AZ @ w for q in Ms],str(R.status),mn
def write(fn,sm,hw,CH,tH,Dc,w,kap):
    rd=lambda x:float('%.9g'%x); kap=round(kap,7)
    with open(fn,'w') as f:
        f.write('# sm hw ; CH tH T kap wT h0 r wa ; number of rings ; rings: centre c, dx, b=h^2, weight at s=sm (Curated by Paata Ivanisvili)\n')
        f.write('%.6f %.6f\n%.6g %.6g %.9g %.7f %.9g %.9g %.6g %.9g\n%d\n'%(sm,hw,CH,tH,Dc.T,kap,w[0],Dc.h0,Dc.r,w[-1],Dc.ng))
        for z,x,n in zip(Dc.Z[:Dc.ng],w[1:-1],Dc.nat): f.write('%d %.6g %.6g %.9g\n'%(int(z[0]),z[1],z[2],rd(x*n)))
if __name__=="__main__":
    sm,hw,CH,tH,mu=map(float,sys.argv[1:6]); fn=sys.argv[6]; kw=eval(sys.argv[7]) if len(sys.argv)>7 else {}
    Y=fine(); t=time.time(); Dc=Dic1(sm,**kw); Ms=[Mat(Par(sm+d,CH,tH),Dc,Y) for d in ((0,-hw,hw) if hw>0 else (0,))]; print('rings',Dc.ng,'fine grid',len(Y),'%.0fs'%(time.time()-t),flush=True)
    w,kap,E,st,mn=solve_ex(Ms,2 if hw>0 else 0,mu); write(fn,sm,hw,CH,tH,Dc,w,kap)
    Y2=fine(k=.61); 
    for d in np.linspace(-hw,hw,5 if hw>0 else 1): e=Ev(fn,sm+d); v=np.concatenate([e.S(Y2[i:i+2000]) for i in range(0,len(Y2),2000)]); i=np.argmin(v); print('   s %.5f from file: E %.5f min S %.5f at c %d dx %.3g b %.3g'%(sm+d,e.E(),v[i],Y2[i,0],Y2[i,1],Y2[i,2]),flush=True)
