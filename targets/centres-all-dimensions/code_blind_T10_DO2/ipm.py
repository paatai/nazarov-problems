# Curated by Paata Ivanisvili
"""Small dense primal-dual interior point method (HKM direction, predictor-corrector) for
   min c^T y  s.t.  S_b = sum_i y_i F_{b,i} - F_{b,0} >= 0 ;   dual: max sum tr(F_{b,0} X_b), sum_b tr(F_{b,i} X_b)=c_i, X_b >= 0.
It only proposes X; every bound is verified afterwards in exact arithmetic."""
import numpy as np, scipy.linalg as sl, time
def solve(F,F0,c,maxit=80,tol=1e-9,verbose=False,x0=10.,s0=10.,fr=0.95):
    """F: list of (index array I_b, array (len(I_b),n,n)); F0 list of (n,n)"""
    m=len(c); nb=len(F); ns=[f0.shape[0] for f0 in F0]; N=sum(ns)
    X=[x0*np.eye(n) for n in ns]; S=[s0*np.eye(n) for n in ns]; y=np.zeros(m)
    Fv=[f.reshape(len(I),-1) for I,f in F]
    def A(Xs):
        r=np.zeros(m)
        for b in range(nb): r[F[b][0]]+=Fv[b] @ Xs[b].reshape(-1)
        return r
    def Fy(v): return [(v[F[b][0]] @ Fv[b]).reshape(ns[b],ns[b]) for b in range(nb)]
    def steplen(M,D):
        L=np.linalg.cholesky(M); T=sl.solve_triangular(L,D,lower=True); T=sl.solve_triangular(L,T.T,lower=True)
        w=np.linalg.eigvalsh((T+T.T)/2)[0]
        return 1e9 if w>=0 else -1.0/w
    best=None
    for it in range(maxit):
        mu=sum(np.sum(X[b]*S[b]) for b in range(nb))/N
        rp=c-A(X); FY=Fy(y); Rd=[FY[b]-F0[b]-S[b] for b in range(nb)]
        pobj=c @ y; dobj=sum(np.sum(F0[b]*X[b]) for b in range(nb))
        ep=np.abs(rp).max(); ed=max(np.abs(R).max() for R in Rd)
        if verbose: print(it,'mu %.2e rp %.2e rd %.2e pobj %.8f dobj %.8f'%(mu,ep,ed,pobj,dobj),flush=True)
        if mu<tol and ep<tol*10 and ed<tol*10: break
        try:
            Si=[]
            for b in range(nb):
                L=np.linalg.cholesky(S[b]); Li=sl.solve_triangular(L,np.eye(ns[b]),lower=True); Si.append(Li.T @ Li)
            B=np.zeros((m,m))
            for b in range(nb):
                I,f=F[b]; G=(X[b] @ f @ Si[b]).transpose(0,2,1).reshape(len(I),-1)
                B[np.ix_(I,I)]+=Fv[b] @ G.T
            B=(B+B.T)/2
            reg=1e-14*np.trace(B)/m
            cf=sl.cho_factor(B+reg*np.eye(m))
        except np.linalg.LinAlgError:
            break
        except sl.LinAlgError:
            break
        def direction(sig,corr=None):
            Rs=[sig*mu*Si[b]-X[b] @ Rd[b] @ Si[b]-(corr[b] @ Si[b] if corr else 0) for b in range(nb)]
            rhs=A([ (R+R.T)/2 for R in Rs])-c
            dy=sl.cho_solve(cf,rhs)
            # one refinement step
            dy+=sl.cho_solve(cf,rhs-B @ dy)
            Fd=Fy(dy); dS=[Fd[b]+Rd[b] for b in range(nb)]
            dX=[]
            for b in range(nb):
                T=sig*mu*Si[b]-X[b]-X[b] @ dS[b] @ Si[b]-(corr[b] @ Si[b] if corr else 0)
                dX.append((T+T.T)/2)
            return dy,dS,dX
        try:
            dy,dS,dX=direction(0.0)
            ax=min(1.0,fr*min(steplen(X[b],dX[b]) for b in range(nb))); as_=min(1.0,fr*min(steplen(S[b],dS[b]) for b in range(nb)))
            mua=sum(np.sum((X[b]+ax*dX[b])*(S[b]+as_*dS[b])) for b in range(nb))/N
            sig=min(1.0,max((mua/mu)**2 if min(ax,as_)>0.3 else 0.5,1e-3)); 
            if min(ax,as_)<0.1: sig=max(sig,0.6)
            dy,dS,dX=direction(sig,[dX[b] @ dS[b] for b in range(nb)] if min(ax,as_)>0.2 else None)
            ax=min(1.0,fr*min(steplen(X[b],dX[b]) for b in range(nb))); as_=min(1.0,fr*min(steplen(S[b],dS[b]) for b in range(nb)))
        except np.linalg.LinAlgError:
            break
        if max(ax,as_)<1e-6: break
        X=[X[b]+ax*dX[b] for b in range(nb)]; S=[S[b]+as_*dS[b] for b in range(nb)]; y=y+as_*dy
    return dict(X=X,S=S,y=y,pobj=c @ y,it=it,mu=mu,rp=ep,rd=ed)
