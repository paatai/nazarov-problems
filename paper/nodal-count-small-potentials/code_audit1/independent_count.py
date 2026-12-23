# Curated by Paata Ivanisvili
# usage: independent_count.py n p step ppw   (run in this folder)
# Independent count of nodal domains: grid that contains the symmetry circles x_j=0 (odd functions are set to 0 there exactly, so exact crossings join nothing).
import numpy as np, time, sys
sys.path.insert(0,'../code')
import count_nodal_domains as P
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
class Ind:
    def __init__(s,n,ppw):
        s.n=n; s.Nt=2*((n*ppw//2+3)//2); s.Np=4*((n*ppw+3)//4)
        th=np.arange(1,s.Nt)*np.pi/s.Nt; s.T=P.legendre(n,np.cos(th)); ph=np.arange(s.Np)*2*np.pi/s.Np; m=np.arange(n+1)[:,None]
        s.C,s.S=np.cos(m*ph)/np.sqrt(np.pi),np.sin(m*ph)/np.sqrt(np.pi); s.C[0]/=np.sqrt(2); s.pole=np.sqrt((2*n+1)/2)/np.sqrt(2*np.pi)
        s.w=np.sin(th)[:,None]*np.ones(s.Np); s.w/=s.w.sum()
    def count(s,cc,cs,kind,ms):
        n=s.n; f=(s.T.T*cc)@s.C+(s.T.T*cs)@s.S; q=s.Np//4; e=ms[0]%2
        o1=(e==1) if kind=='c' else (e==0); o3=(kind=='s'); o2=((n-e)%2==1)
        if o3: f[:,0]=0; f[:,2*q]=0
        if o1: f[:,q]=0; f[:,3*q]=0
        if o2: f[s.Nt//2-1]=0
        M=abs(f).max(); g=np.sign(f).astype(int); Nr,Np=f.shape; idx=np.arange(Nr*Np).reshape(Nr,Np); R=lambda z:np.roll(z,-1,1)
        E=[]
        def add(a,b,c): E.append((a[c],b[c]))
        add(idx,R(idx),(g==R(g))&(g!=0)); add(idx[:-1],idx[1:],(g[:-1]==g[1:])&(g[:-1]!=0))
        A,B,C,D=f[:-1],R(f)[:-1],f[1:],R(f)[1:]; a,b,c,d=idx[:-1],R(idx)[:-1],idx[1:],R(idx)[1:]
        amb=(A*D>0)&(B*C>0)&(A*B<0); s0=A+D-B-C; sad=np.where(amb,(A*D-B*C)/np.where(s0==0,1,s0),0.)
        add(a,d,amb&(sad*A>0)); add(b,c,amb&(sad*B>0))
        # corners with zeros: diagonal neighbours across a zero corner are not joined (exact zero lines)
        pn,ps=cc[0]*s.pole,cc[0]*s.pole*(-1)**n; N=Nr*Np
        for k,(row,val) in enumerate(((0,pn),(-1,ps))):
            if abs(val)>1e-10*M: j=idx[row][g[row]==np.sign(val)]; E.append((np.full(len(j),N+k),j))
        i=np.concatenate([z[0] for z in E]); j=np.concatenate([z[1] for z in E])
        _,lab=connected_components(coo_matrix((np.ones(len(i),np.int8),(i,j)),shape=(N+2,N+2)),directed=False)
        big=abs(f).ravel()>1e-10*M
        return len(np.unique(lab[:N][big])),float((s.w.ravel()*(~big)).sum())
n,p,step,ppw=map(int,sys.argv[1:5]); ev=P.blocks(n,p)[::step]; C=P.Counter(n,ppw); I=Ind(n,ppw); t0=time.time(); A=[];B=[];U=[];W=[]
for e,kind,ms,v in ev:
    cc,cs=np.zeros(n+1),np.zeros(n+1); (cc if kind=='c' else cs)[ms]=v
    x,u=C.count(cc,cs); y,w=I.count(cc,cs,kind,ms); A.append(x);B.append(y);U.append(u);W.append(w)
A,B=np.array(A),np.array(B)
print(f'n={n} p={p} ppw={ppw}: {len(A)} functions; paper D/n^2 mean {A.mean()/n**2:.4f} max {A.max()/n**2:.4f} | independent mean {B.mean()/n**2:.4f} max {B.max()/n**2:.4f} | counts differ for {(A!=B).sum()}, max diff {abs(A-B).max()}, mean diff {(B-A).mean():.2f} | unresolved share: grid {np.mean(U):.4f}, area {np.mean(W):.4f}, max area {np.max(W):.3f} [{time.time()-t0:.0f}s]',flush=True)
