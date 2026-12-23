# Curated by Paata Ivanisvili
# Evidence only (linear program with constraint generation, floating point) for d = 3, Section 6 of IDEA_mean_width.md.
# Unknowns: phi (piecewise linear), omega >= 0 (piecewise linear), polynomials H1 (degree m1), H2 (degree m2), V1(tau), V2(tau)
# (piecewise linear), s.  Maximize s subject to
# (6.1) beta*phi(al)+al*phi(-be)+beta*omega(al)*di+al*omega(-be)*dj <= (al+be)*[max(al,b'+be/3+dj,b'-al/3+di)+max(be,al/3-b'+di,-be/3-b'+dj)]
# (6.2) J_phi(tau)+Theta(p,y)+E_rho F_p(p+rho(y-p))+<y-q_p,V1 v+V2 p> >= r+s for tau=<p,v> in [-1+eps_3(r),1], |y|<=1.
# After each solution both inequalities are tested at random points off the grid, and violated constraints are added.
# The reported "certified" value is s minus the largest violation of (6.2) minus the effect of the largest violations of (6.1).
import numpy as np, math, time, sys
import scipy.sparse as sp
from scipy.optimize import linprog
d=3; E=[d/(d+k) for k in range(12)]
def eps_of_r(d,r):
    Y=(d-1)*r; tp=(d*d-1-Y*Y)/(2*Y); return (1-tp)*(d+1)/d
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]=r[i+j]+x*y
    return r
def ep(c): return sum(x*E[k] for k,x in enumerate(c))
def monos(deg): return [(j,k) for j in range(deg+1) for k in range(deg//2+1) if j+2*k<=deg]
def hats(pts,x):
    k=np.clip(np.searchsorted(pts,x)-1,0,len(pts)-2); return k,(x-pts[k])/(pts[k+1]-pts[k])
class LP:
    def __init__(s,r,m1=2,m2=3,nt=15,nu=(48,80)):
        s.r=r; s.t=1-eps_of_r(d,r); s.bp=2*r/3; s.m1,s.m2=m1,m2
        g=np.concatenate([np.linspace(.04,1,25),np.exp(np.linspace(0,math.log(40),38))[1:]]); s.N=N=len(g); s.g=g
        s.pts=np.concatenate([-g[::-1],[0],g]); s.idx=np.concatenate([N+np.arange(N)[::-1],[2*N],np.arange(N)])
        gw=np.array([0,.12,.25,.4,.55,.7,.85,1.,1.15,1.35,1.7,2.5,5.]); s.ptw=np.concatenate([-gw[::-1][:-1],gw]); s.NW=len(s.ptw)
        s.off=2*N+1; s.oF=s.off+s.NW; s.nF=len(monos(m1))+len(monos(m2)); s.oV=s.oF+s.nF
        s.tg=-s.t+(1+s.t)*np.linspace(0,1,nt)**1.2; s.nt=nt; s.ncol=s.oV+2*nt+1
        xb,wb=np.polynomial.legendre.leggauss(nu[0]); xb=(xb+1)/2; wb=wb/2; ps=(np.arange(nu[1])+.5)/nu[1]*2*np.pi
        b=np.repeat(xb,nu[1]); sn=np.sqrt(1-b*b); s.U=np.stack([b,sn*np.tile(np.cos(ps),nu[0]),sn*np.tile(np.sin(ps),nu[0])],1); s.wu=np.repeat(wb,nu[1])/nu[1]
        M=6000; th=(np.arange(M)+.5)/M*np.pi-np.pi/2; s.cb=np.cos(th); s.tb=np.tan(th); s.M=M
    def W(s,al,be,di,dj):
        return np.maximum(np.maximum(al,s.bp+be/3+dj),s.bp-al/3+di)+np.maximum(np.maximum(be,al/3-s.bp+di),-be/3-s.bp+dj)
    def phirow(s,x):      # indices/weights of phi(x), linear continuation outside
        k,l=hats(s.pts,x); lo=x<s.pts[0]; hi=x>s.pts[-1]; i0,i1=s.idx[k],s.idx[k+1]; w0,w1=1-l,l.copy()
        w0=np.where(lo,x/s.pts[0],np.where(hi,0,w0)); w1=np.where(lo,0,np.where(hi,x/s.pts[-1],w1)); return i0,w0,i1,w1
    def pair(s,al,be,di,dj):
        n=len(al); rr=np.arange(n); sc=1/((al+be)*(1+np.maximum(al,be))); C=[];V=[]
        for x,o in ((al,be),(-be,al)):
            i0,w0,i1,w1=s.phirow(x); C+=[i0,i1]; V+=[o*w0*sc,o*w1*sc]
        for x,o in ((al,be*di),(-be,al*dj)):
            k,l=hats(s.ptw,np.clip(x,s.ptw[0],s.ptw[-1])); C+=[s.off+k,s.off+k+1]; V+=[o*(1-l)*sc,o*l*sc]
        return sp.coo_matrix((np.concatenate(V),(np.tile(rr,len(C)),np.concatenate(C))),shape=(n,s.ncol)).tocsr(),s.W(al,be,di,dj)/(1+np.maximum(al,be))
    def py(s,tau,Y):
        sb=math.sqrt(max(0,1-tau*tau)); p=np.array([tau,sb,0]); qp=np.array([s.bp,0,0])-p/3; row=np.zeros(s.ncol); ww=s.cb*np.pi/s.M/4
        i0,w0,i1,w1=s.phirow(tau+sb*s.tb); np.add.at(row,i0,ww*w0); np.add.at(row,i1,ww*w1); Q=np.tile(row,(len(Y),1))
        k,l=hats(s.ptw,np.clip((s.U@p)/s.U[:,0],s.ptw[0],s.ptw[-1])); m=len(k)
        H=sp.coo_matrix((np.concatenate([s.wu*(1-l),s.wu*l]),(np.tile(np.arange(m),2),np.concatenate([k,k+1]))),shape=(m,s.NW)).tocsr()
        Q[:,s.off:s.off+s.NW]=(H.T@np.maximum((Y-qp)@s.U.T,0).T).T
        yb=Y[:,0]; h=Y@p; n_=(Y**2).sum(1); one=0*yb+1; a=[one,-(1-h)]; bb=[tau*one,yb-tau]; nn=[one,-2*(1-h),n_+1-2*h]
        def pw(x,k):
            z=[one]
            for _ in range(k): z=mul(z,x)
            return z
        c=s.oF
        for j,kk in monos(s.m1): Q[:,c]=ep(mul(a,mul(pw(bb,j),pw(nn,kk)))); c+=1
        for j,kk in monos(s.m2): Q[:,c]=tau*ep(mul(pw(bb,j),pw(nn,kk))); c+=1
        k=int(np.clip(np.searchsorted(s.tg,tau)-1,0,s.nt-2)); l=(tau-s.tg[k])/(s.tg[k+1]-s.tg[k])
        for q,wq in ((k,1-l),(k+1,l)): Q[:,s.oV+2*q]+=wq*(yb-qp[0]); Q[:,s.oV+2*q+1]+=wq*(h-qp@p)
        Q[:,-1]=-1; return Q
    def randpair(s,rng,n):
        al=np.exp(rng.uniform(-5,4,n)); be=al*np.exp(rng.normal(0,.5,n)); z=lambda:np.where(rng.random(n)<.35,0,rng.exponential(.4,n)*rng.choice([.03,.3,1,4],n))
        di,dj=z(),z(); m=rng.random(n)<.25; dj=np.where(m,np.maximum(al-s.bp-be/3,0),dj); return al,be,di,dj
    def randy(s,rng,n):
        Y=rng.normal(size=(n,3)); m=rng.random(n)<.6; Y[m,2]=0; Y/=np.linalg.norm(Y,axis=1)[:,None]; Y*=np.where(rng.random(n)<.5,1,rng.random(n)**.4)[:,None]; Y[:,2]=abs(Y[:,2]); return Y
def solve(r,rounds=6,seed=0,verbose=True,**kw):
    L=LP(r,**kw); rng=np.random.default_rng(seed); g=L.g; A,B=np.meshgrid(g,g,indexing='ij'); m=np.abs(np.log(A/B))<1.0; al,be=A[m],B[m]
    dj1=np.maximum(al-L.bp-be/3,0); di1=np.maximum(4*al/3-L.bp,0); o=0*al; P=[L.pair(al,be,x,y) for x,y in ((o,o),(o,dj1),(di1,o),(di1,dj1),(o,o+6),(o+6,o),(o+6,o+6))]
    T=[p[0] for p in P]; b=[p[1] for p in P]; Qs=[]
    for tau in np.unique(np.concatenate([L.tg,.5*(L.tg[1:]+L.tg[:-1])])): Qs.append(L.py(min(tau,1-1e-6),L.randy(rng,260)))
    c=np.zeros(L.ncol); c[-1]=-1; bnd=[(-200,200)]*L.ncol; bnd[2*L.N]=(-5,L.bp)
    for j in range(L.off,L.off+L.NW): bnd[j]=(0,2)
    bnd[L.off+L.NW//2]=(0,1)
    for j in range(L.oF,L.ncol-1): bnd[j]=(-20,20)
    bnd[-1]=(-1,1); hist=[]
    for k in range(rounds):
        Q=np.concatenate(Qs); Aub=sp.vstack(T+[sp.csr_matrix(-Q)]).tocsr(); bub=np.concatenate(b+[np.full(len(Q),-r)]); t0=time.time()
        for meth in ('highs-ipm','highs-ds'):
            res=linprog(c,A_ub=Aub,b_ub=bub,bounds=bnd,method=meth,options=dict(time_limit=240))
            if res.x is not None: break
        if res.x is None: return L,None,hist
        x=res.x; v1=0; prof=np.zeros(8)
        for _ in range(4):
            q=L.randpair(rng,500000); M_,W_=L.pair(*q); v=M_@x-W_; v1=max(v1,v.max()); i=np.argsort(-v)[:1500]; i=i[v[i]>5e-5]
            if len(i): T.append(M_[i]); b.append(W_[i])
        v2=0
        for tau in rng.uniform(-L.t,1,40):
            Y=L.randy(rng,1500); R=L.py(tau,Y); v=r-R@x; v2=max(v2,v.max()); i=np.argsort(-v)[:25]; i=i[v[i]>5e-5]
            if len(i): Qs.append(R[i])
        hist.append((-res.fun,v1,v2)); 
        if verbose: print('   r=%.3f round %d: s=%+.5f, off-grid violation: (6.1) relative %.5f, (6.2) %.5f  (%.0fs, %s)'%(r,k,-res.fun,v1,v2,time.time()-t0,Aub.shape),flush=True)
    return L,x,hist
if __name__=='__main__':
    for z in sys.argv[1:]: solve(float(z))
