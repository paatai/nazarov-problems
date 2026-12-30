# Curated by Paata Ivanisvili
# interface to barrier.so (search tool, floating point)
import ctypes,os,time,numpy as np,scipy.sparse as sp
_L={}
def lib(nm):
    if nm not in _L: _L[nm]=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),nm+'.so')); getattr(_L[nm],'solve_'+nm).restype=ctypes.c_int
    return getattr(_L[nm],'solve_'+nm)
def bsolve(A,b,cl,node,nn,eps,mar3=1e-7,t0=1.0,fac=12.0,delta=1e-9,lo=4e-4,frac=.4,inf=5e-5,maxit=160,verb=0,method='pdip',S0=1.0,Z0=1.0):
    """A,b,cl: constraints b-Ax in K, cl=[(type,dim)], type 1 = positive semidefinite, 0 = half-lines; maximize x[eps].  returns status (1 ok, 2 infeasible), x, info"""
    nr,nv=A.shape; Ac=A.tocsc(); e=np.zeros(nr); s_=slice(Ac.indptr[eps],Ac.indptr[eps+1]); e[Ac.indices[s_]]=Ac.data[s_]; dg=np.zeros(nr,bool); r=0
    for ty,d in cl:
        if ty==1: dg[r+np.array([j*(j+1)//2+j for j in range(d)])]=True; r+=d*(d+1)//2
        else: dg[r:r+d]=True; r+=d
    miss=np.where(dg&(b==0)&(e==0))[0]; A=(A+sp.csc_matrix((np.full(len(miss),mar3),(miss,np.full(len(miss),eps))),shape=A.shape)).tocsc()
    cs=np.sqrt(np.asarray(A.multiply(A).sum(axis=0)).ravel()); cs=np.where(cs>0,cs,1.0); M=(A @ sp.diags(1/cs)).tocsr(); M.sort_indices(); q=np.zeros(nv); q[eps]=-1/cs[eps]; x=np.zeros(nv); x[eps]=-cs[eps]
    I=lambda a: np.ascontiguousarray(a,dtype=np.int32); F=lambda a: np.ascontiguousarray(a,dtype=np.float64); ip=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int)); fp=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    ct,cd=I([c[0] for c in cl]),I([c[1] for c in cl]); pt,ix,va,bb,qq,nd,par,info=I(M.indptr),I(M.indices),F(M.data),F(b),F(q),I(node),F([t0,fac,delta,lo,frac,inf,maxit,verb] if method=='barrier' else [S0,Z0,delta,lo,frac,inf,min(maxit,90),verb]),np.zeros(8)
    st=lib(method)(ctypes.c_int(nv),ctypes.c_int(nr),ctypes.c_int(len(cl)),ip(ct),ip(cd),ip(pt),ip(ix),fp(va),fp(bb),fp(qq),ip(nd),ctypes.c_int(nn),ctypes.c_int(int(eps)),ctypes.c_double(1/cs[eps]),fp(x),fp(par),fp(info)); return st,x/cs,info

def bsolve_eq(A,b,cl,node,nn,eps,**kw):
    """as bsolve, with additional equality rows (type 2, right side 0) that involve global variables only: eliminated by Gauss-Jordan elimination"""
    A=A.tocsr(); nr,nv=A.shape; eq=[]; keep=[]; cl2=[]; r=0
    for ty,d in cl:
        k=d*(d+1)//2 if ty==1 else d
        if ty==2: eq+=list(range(r,r+k))
        else: keep+=list(range(r,r+k)); cl2.append((ty,d))
        r+=k
    E=A[eq].toarray(); piv=[]; glob=np.where(node<0)[0]; assert not np.abs(E[:,node>=0]).any() and not np.abs(b[eq]).any()
    for i in range(len(eq)):
        c=[g for g in glob if g not in piv and g!=eps]; p=c[int(np.argmax(np.abs(E[i,c])))]
        if abs(E[i,p])<1e-12: continue
        E[i]/=E[i,p]; piv.append(p)
        for h in range(len(eq)):
            if h!=i and E[h,p]!=0: E[h]-=E[h,p]*E[i]
    free=[v for v in range(nv) if v not in set(piv)]; pos={v:q for q,v in enumerate(free)}; ri=list(range(len(free))); I=list(free); J=ri[:]; V=[1.0]*len(free); rows=[h for h in range(len(eq)) if np.abs(E[h]).max()>1e-12]
    for h,p in zip(rows,piv):
        for v in np.nonzero(np.abs(E[h])>1e-14)[0]:
            if v!=p: I.append(p); J.append(pos[v]); V.append(-E[h,v])
    N=sp.csc_matrix((V,(I,J)),shape=(nv,len(free))); A2=(A[keep] @ N).tocsr(); A2.data[np.abs(A2.data)<1e-14]=0; A2.eliminate_zeros(); b2=np.asarray(b)[keep]; zero=(np.diff(A2.indptr)==0)&(b2==0)
    # rows that vanish identically after the elimination: drop the half-lines 0>=0, and remove identically vanishing rows and columns of the matrix cones
    kp=[]; cl3=[]; r=0
    for ty,d in cl2:
        if ty==0: q=[r+i for i in range(d) if not zero[r+i]]; kp+=q; cl3+=([(0,len(q))] if q else []); r+=d
        else:
            ix=[j for j in range(d) if not zero[r+j*(j+1)//2+j]]; out=[j for j in range(d) if j not in ix]
            for j in out: assert all(zero[r+max(i,j)*(max(i,j)+1)//2+min(i,j)] for i in range(d)), 'matrix cone without interior'
            kp+=[r+j*(j+1)//2+i for j in ix for i in ix if i<=j]; cl3+=([(1,len(ix))] if ix else []); r+=d*(d+1)//2
    st,y,info=bsolve(A2[kp].tocsc(),b2[kp],cl3,node[free],nn,pos[eps],**kw); return st,N @ y,info
