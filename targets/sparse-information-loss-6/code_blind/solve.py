# Curated by Paata Ivanisvili
from sym import *
import clarabel, scipy.linalg as sl
class SDP:
    def __init__(s,level=4,LS=None):
        L,S=LS if LS else make_blocks(level); s.L,s.S=L,S
        mons,rows,cols,vals,s.info,s.sst,s.ncol=assemble(L,S)
        # add monomials of J: build once at a generic point
        J=total(build(0.6,0.8,float),0.6)
        for P in (J,kap,nrm):
            for k in P.d: 
                if k not in mons: mons[k]=len(mons)
        s.mons=mons; nm=len(mons)
        s.M=sp.csc_matrix(([float(v) for v in vals],(rows,cols)),shape=(nm,s.ncol))
        s.exact=(rows,cols,vals)
        # independent equations
        full=np.concatenate([s.M.toarray(),s.vec(kap)[:,None],s.vec(nrm)[:,None],np.array([s.vec(total(build(np.cos(t),np.sin(t),float),np.cos(t))) for t in np.linspace(0.1,1.4,25)]).T],1)
        qr=sl.qr(full.T,mode='r',pivoting=True); R=np.abs(np.diag(qr[0])); s.rank=int((R>1e-9*R[0]).sum()); s.piv=np.sort(qr[1][:s.rank])
        # svec map: variable = svec entries
        cones=[]; s.scale=np.ones(s.ncol); s.order=[]
        for name,irr,n,st in s.info:
            pos={}; k=st
            for i in range(n):
                for j in range(i,n): pos[i,j]=k; k+=1
            for j in range(n):
                for i in range(j+1):
                    s.order.append(pos[i,j]); s.scale[pos[i,j]]=1.0 if i==j else 2**-0.5
            cones.append(clarabel.PSDTriangleConeT(n))
        s.cones=cones; s.nsc=s.ncol-s.sst
    def vec(s,P):
        v=np.zeros(len(s.mons))
        for k,x in P.d.items(): v[s.mons[k]]=float(x)
        return v
    def solve(s,om,mu=0.0,dfix=None,verbose=False,obj='delta',Jfun=None):
        """max delta s.t. J = delta*(kap+c nrm)+certificate with all Gram blocks >= 0 ; or, dfix given, max t with blocks >= t I"""
        c=(1-om**2)/(1+om**2); sn=2*om/(1+om**2)
        J=s.vec(total(build(c,sn,float),c)) if Jfun is None else Jfun(c,sn)
        m0=s.vec(kap)+c*s.vec(nrm)
        # variables: y (svec, in order), scalars, last variable (delta or t)
        nv=s.ncol+1; perm=np.array(s.order+list(range(s.sst,s.ncol)))
        Ms=(s.M @ sp.diags(s.scale))[:,perm]
        Aeq=Ms[s.piv]; 
        if dfix is None: last=m0[s.piv]; b=J[s.piv]
        else:
            # blocks G = G' + t I
            tI=np.zeros(s.ncol)
            for name,irr,n,st in s.info:
                k=st
                for i in range(n): tI[k]=1.0; k+=n-i
            tI[s.sst:]=1.0
            last=(s.M @ tI)[s.piv]; b=J[s.piv]-dfix*m0[s.piv]
        A1=sp.hstack([Aeq,sp.csc_matrix(last[:,None])])
        nsv=s.sst
        A2=sp.hstack([-sp.identity(s.ncol),sp.csc_matrix((s.ncol,1))])
        A3=sp.csc_matrix(([1.0],([0],[s.ncol])),shape=(1,nv))
        A=sp.vstack([A1,A2,A3]).tocsc(); bb=np.concatenate([b,np.zeros(s.ncol),[1.0 if dfix is None else 10.0]])
        cones=[clarabel.ZeroConeT(len(s.piv))]+s.cones+[clarabel.NonnegativeConeT(s.nsc+1)]
        q=np.zeros(nv); q[-1]=-1
        st=clarabel.DefaultSettings(); st.verbose=verbose; st.max_iter=200
        sol=clarabel.DefaultSolver(sp.csc_matrix((nv,nv)),q,A,bb,cones,st).solve()
        x=np.array(sol.x); v=np.zeros(s.ncol); v[perm]=x[:-1]; v=v*s.scale
        if dfix is not None: v=v+x[-1]*tI
        return str(sol.status),x[-1],v,c,sn
    def blocks(s,v):
        r=[]
        for name,irr,n,st in s.info:
            G=np.zeros((n,n)); k=st
            for i in range(n):
                for j in range(i,n): G[i,j]=G[j,i]=v[k]; k+=1
            r.append((name,irr,G))
        return r
if __name__=='__main__':
    t0=time.time(); S=SDP(int(sys.argv[1])); print('rank',S.rank,'of',len(S.mons),'%.1f'%(time.time()-t0))
    for om in [float(v) for v in sys.argv[2:]]:
        t0=time.time(); st,d,v,c,sn=S.solve(om); print('om %.4f c %.4f %s delta %.6f time %.1f'%(om,c,st,d,time.time()-t0),flush=True)
