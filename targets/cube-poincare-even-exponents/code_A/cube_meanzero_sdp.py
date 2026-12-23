# Curated by Paata Ivanisvili
"""Evidence only (floating point; not part of any proof).  Section 7 of constructor_A.md: the certificate scheme at q = 6 on the cube, for
mean-zero g (all six sets non-empty), with gamma = 1:

   (s/6+c_1)(s/6+c_2) X = (s/6+c_2) K_{G_1} + (s/6+c_1) K_{G_2} + (s/6+c_1)(s/6+c_2) K_{G_0} ,      G_0, G_1, G_2 >= 0 ,

for all sextuples of finite sets with empty symmetric difference.  The local cubic features are the 30 features of gaussian_limit_sdp.py
together with all their degenerations (coinciding indices, enlarged types); they are restricted to combinations that vanish at the single
coordinate g = x_1, where equality holds.  The program  min trace  subject to these equations is solved by a dense primal-dual interior
point method.  If it meets a vector y with b.y > 0 and A^T y negative definite, the equations have no solution (Farkas): otherwise
0 < b.y = <X, A^T y> <= 0.  The program then stops and prints the two margins b.y/|y| and -lambda_max(A^T y)/|y| (the rows of A are
orthonormal).  They have to be compared with the rounding error of the equations, about 10^-16 / cut.  Equations with relative singular
value below `cut` are dropped; this only relaxes the program, so a negative result with a large cut is more reliable than one with a small cut.
This test is strict.  A weaker reading of the printed numbers: the matrix Z = C - A^T y - R_d is positive definite, C = 1, the entries of R_d
are at most dinf and the blocks have size at most 35, so every solution has trace at least dual / (1 + 35 dinf) (weak duality, up to rounding).
With the option `clt` only sextuples of the central limit regime are used (every element in exactly two of the sets).  This is a control for
the solver: by gaussian_limit_sdp.py a solution exists there, so the program must not report "no solution".
With the option `full` the summed index pairs may also be enlarged to triples (more features).
usage: python3 cube_meanzero_sdp.py [number of sextuples] [maximal number of iterations] [cut] [full|clt]     (several minutes, about 3 GB)
"""
import sys
import time
import scipy.linalg as sl
from gaussian_limit_sdp import *

if "clt" not in sys.argv: EVEN[:]=[s for s in range(64) if s and bin(s).count("1")%2==0]
T0=time.time()


def merges(f):
    mk,sm=f; out=set()
    n=len(mk)
    for i in range(n):
        for j in range(i+1,n): out.add(F(tuple(mk[k] for k in range(n) if k not in (i,j))+(mk[i]|mk[j],),*sm))
        for j in range(len(sm)): out.add(F(tuple(mk[k] for k in range(n) if k!=i)+(mk[i]|sm[j],),*(sm[:j]+sm[j+1:])))
    for i in range(len(sm)):
        for j in range(i+1,len(sm)): out.add(F(mk,*(tuple(sm[k] for k in range(len(sm)) if k not in (i,j))+(sm[i]|sm[j],))))
    return out
def enlarge(f,marks=True,summ=True):
    mk,sm=f; out=set()
    if marks:
        for i in range(len(mk)):
            for t in range(1,8):
                if t!=mk[i] and t&mk[i]==mk[i]: out.add(F(mk[:i]+(t,)+mk[i+1:],*sm))
    if summ:
        for i in range(len(sm)):
            if pc(sm[i])==2: out.add(F(mk,*(sm[:i]+(7,)+sm[i+1:])))
    return out
def closure(L,marks=True,summ=True):
    S=set(L); fr=list(L)
    while fr:
        f=fr.pop()
        for g in merges(f)|enlarge(f,marks,summ):
            if g not in S: S.add(g); fr.append(g)
    return S

def nullb(blocks,A):
    N=[]
    for b in blocks:
        r=[0]*8; r[7]=1; k,u=b.rawid
        if k==0: V=A.table(b.rawid,0,tuple(r))[[0]]@b.B
        elif k==1 and u==1: V=A.table(b.rawid,0,tuple(r))[[7]]@b.B
        else: V=np.zeros((0,b.B.shape[1]))
        N.append(sl.null_space(V) if V.size and np.abs(V).max()>0 else np.eye(b.B.shape[1]))
    return N

def ipm(As,b,maxit=60,tol=1e-9,log=print,scaleX=10.,scaleZ=1.):
    """As: list of (m,d,d) symmetric arrays"""
    m=len(b); ds=[a.shape[1] for a in As]; n=sum(ds); X=[np.eye(d)*scaleX for d in ds]; Z=[np.eye(d)*scaleZ for d in ds]; C=[np.eye(d) for d in ds]; y=np.zeros(m); F=[a.reshape(m,-1) for a in As]; t0=time.time(); hist=[]; why="iteration limit, no conclusion"; best=0.
    for it in range(maxit):
        AX=sum(f@x.ravel() for f,x in zip(F,X)); rp=b-AX; Rd=[c-(f.T@y).reshape(d,d)-z for c,f,z,d in zip(C,F,Z,ds)]
        mu=sum((x*z).sum() for x,z in zip(X,Z))/n; pinf=np.linalg.norm(rp)/(1+np.linalg.norm(b)); dinf=max(np.abs(r).max() for r in Rd); tr=sum(np.trace(x) for x in X); dual=b@y
        log("it %d mu %.1e pinf %.1e dinf %.1e trace %.4f dual %.4f mineigX %.1e %.0fs"%(it,mu,pinf,dinf,tr,dual,min(np.linalg.eigvalsh(x)[0] for x in X),time.time()-t0)); hist.append((pinf,tr,dual))
        lam=max(np.linalg.eigvalsh((f.T@y).reshape(d,d))[-1] for f,d in zip(F,ds))
        ny=np.linalg.norm(y)
        if dual>0 and lam<0: best=min(dual,-lam)/ny
        if pinf<tol and dinf<tol and abs(tr-dual)/(1+abs(tr))<1e-6: why="converged, solution found"; break
        if mu<1e-10: why="stalled with finite trace and dual value, no conclusion"; break
        if best>1e-8: why="no solution: b.y/|y| = %.1e, -lambda_max(A^T y)/|y| = %.1e"%(dual/ny,-lam/ny); break
        Zi=[np.linalg.inv(z) for z in Z]; M=np.zeros((m,m)); g=np.zeros(m)
        for a,f,x,zi,rd in zip(As,F,X,Zi,Rd):
            T=(x@a)@zi; M+=f@T.reshape(m,-1).T; g+=f@(x@rd@zi).ravel()
        M=(M+M.T)/2; M[np.diag_indices(m)]*=1+1e-13
        try: cf=sl.cho_factor(M,lower=True,check_finite=False)
        except Exception: M[np.diag_indices(m)]+=1e-12*np.trace(M)/m; cf=sl.cho_factor(M,lower=True,check_finite=False)
        def direction(sig,corr=None):
            R=[sig*mu*zi-x-(0 if corr is None else c_@zi) for x,zi,c_ in zip(X,Zi,corr or [None]*len(X))] if corr is not None else [sig*mu*zi-x for x,zi in zip(X,Zi)]
            rhs=rp+g-sum(f@((r+r.T)/2).ravel() for f,r in zip(F,R)); dy=sl.cho_solve(cf,rhs,check_finite=False); dZ=[rd-(f.T@dy).reshape(d,d) for rd,f,d in zip(Rd,F,ds)]; dX=[]
            for r,x,dz,zi in zip(R,X,dZ,Zi): q=r-x@dz@zi; dX.append((q+q.T)/2)
            return dy,dZ,dX
        def step(U,D):
            al=1.
            for u,dd in zip(U,D):
                Lc=np.linalg.cholesky(u); Li=sl.solve_triangular(Lc,np.eye(len(u)),lower=True); e=np.linalg.eigvalsh(Li@dd@Li.T)[0]
                if e<0: al=min(al,-1/e)
            return al
        dy,dZ,dX=direction(0.); ap,ad=step(X,dX),step(Z,dZ); mua=sum(((x+ap*dx)*(z+ad*dz)).sum() for x,dx,z,dz in zip(X,dX,Z,dZ))/n; sig=min(1,max(1e-3,(mua/mu)**2)) if min(ap,ad)>.1 else .5
        dy,dZ,dX=direction(sig,[dx@dz for dx,dz in zip(dX,dZ)]); ap,ad=min(1,.95*step(X,dX)),min(1,.95*step(Z,dZ))
        X=[x+ap*dx for x,dx in zip(X,dX)]; Z=[z+ad*dz for z,dz in zip(Z,dZ)]; y=y+ad*dy
    log("stopped at iteration %d: %s"%(it,why))
    return X,y,Z,hist


if __name__=="__main__":
    npts=int(sys.argv[1]) if len(sys.argv)>1 else 5200; maxit=int(sys.argv[2]) if len(sys.argv)>2 else 60; cut=float(sys.argv[3]) if len(sys.argv)>3 else 1e-6; cs=(1.5,5.)
    print("Curated by Paata Ivanisvili\nOutput of cube_meanzero_sdp.py")
    R0={(0,3,0),(0,1,1),(0,0,2),(0,1,2),(0,2,1),(0,0,3),(1,0,1),(1,1,1),(1,2,0),(1,3,0),(1,0,2),(1,1,0),(2,0,1),(2,1,0),(2,2,0),(3,0,0),(2,0,2)}
    S=closure(sorted(allf(3,R0)),marks=True,summ="full" in sys.argv); ok,C=mkok(S); blocks=build({'K':max(len(f[0]) for f in C),'ok':ok})
    six=lambda p: len(set(i for s in p for i in range(6) if (s>>i)&1))==6
    P=[p for p in points(npts,seed=3,weights=[0,0,0,1,3,4,3]) if six(p)]; A=Assembler(blocks); N=nullb(blocks,A); V=np.array([forms(p) for p in P])
    R=np.array([np.concatenate([M.ravel() for M in A.K(c,6)]) for c in P]); Mr=split(blocks,R)
    s,t0,t1,t2,t3=V.T; sp_=s/6; mult=(sp_+cs[0])*(sp_+cs[1]); W=[sp_+cs[1],sp_+cs[0],mult]; sc=1/np.maximum(1,mult*t0); Ms=[]
    for wt in W:
        for M,n_ in zip(Mr,N):
            M=np.einsum('eij,ia,jb->eab',M,n_,n_,optimize=True)
            if M.shape[1]: Ms.append(scale(M*wt[:,None,None],sc)[0])
    parts=[];info=[]
    for M in Ms: d=M.shape[1]; i,j=svec_idx(d); parts.append(M[:,i,j]*np.where(i==j,1,R2)); info.append((d,i,j))
    big=np.hstack(parts)*sc[:,None]; U,sv,Vt=np.linalg.svd(big,full_matrices=False); r=int((sv>cut*sv[0]).sum()); b=(U[:,:r].T@(mult*(t0-t3)*sc))/sv[:r]
    print("features",len(C),"sextuples",len(P),"unknowns",big.shape[1],"equations",r,"(relative singular value above %.0e; above 1e-10: %d)"%(cut,(sv>1e-10*sv[0]).sum()),"linear residual %.0e"%np.abs(big@(Vt[:r].T@b)-mult*(t0-t3)*sc).max(),flush=True)
    As=[];o=0
    for d,i,j in info: a=np.zeros((r,d,d)); x=Vt[:r,o:o+len(i)]/np.where(i==j,1,R2); a[:,i,j]=x; a[:,j,i]=x; As.append(a); o+=len(i)
    ipm(As,b,maxit=maxit,log=lambda *z: print(*z,flush=True))
