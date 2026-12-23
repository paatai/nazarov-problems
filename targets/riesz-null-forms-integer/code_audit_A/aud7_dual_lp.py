# Hostile audit A: own linear programme for dual certificates of the form 4.1 of constructor_A2.md (floating point; evidence only, not a proof).
# Maximize t such that psi^_l(tau) >= t * (largest term) on a grid of points (l,tau), with psi^_1(0)=0 and coefficients bounded in an orthonormal basis (Gram matrix in 500 bits, pivoted Cholesky);
# the solution is tested on a finer grid, and violated points are added. A positive margin and a positive minimum on the test set mean: a certificate seems to exist. Margin 0 means: none on the grid.
# usage: aud7_dual_lp.py s,d,M ...   (indices i >= -M)
import numpy as np, sys, time, flint
from flint import arb, acb, fmpq, arb_mat, ctx
from fractions import Fraction as Fr
from scipy.optimize import linprog
ctx.prec=500
fq=lambda x:(lambda f:fmpq(f.numerator,f.denominator))(Fr(x))
mid=lambda x:arb(x.mid())
def grid(level):
    P=[]; f=[1.,.5][level]
    sm=np.concatenate([[1e-3,.03],np.arange(.1,4,.15*f),np.arange(4,14,.4*f),np.arange(14,60,1.5*f),np.arange(60,200,6*f),np.geomspace(200,3e4,int(24/f))])
    md=np.concatenate([[1e-3,.5],np.arange(1,14,.8*f),np.arange(14,60,2.5*f),np.arange(60,240,8*f),np.geomspace(240,3e5,int(24/f))])
    for l in range(0,24): P+=[(l,float(t)) for t in sm]
    ns=sorted(set([int(x) for x in np.arange(24,80,3*f)]+[int(x) for x in np.geomspace(80,1e5,int(24/f))]))
    for l in ns: P+=[(l,float(t)) for t in md]
    return P
def run(s,d,M,sh=0,rounds=4,verbose=True):
    t0=time.time(); de=arb(fq(d))-arb(fq(s)); hd=arb(d)/2; Dl=hd+1; u0=((de+3)/2-sh)/3
    T=[(i,j,sh-i-j) for i in range(-M,M+1) for j in range(i,3*M+3) if sh-i-j>=j and float(u0+i)>.5]
    idx=sorted(set(x for t in T for x in t)); c=lambda n:(Dl-n).gamma()*(n-1).rgamma(); c0=c(2*u0); m0=idx[0]
    pr=lambda t:((t[0],t[1]),(t[1],t[2]),(t[2],t[0]))
    pairs=sorted(set((min(p),max(p)) for t in T for p in pr(t))); pi={p:i for i,p in enumerate(pairs)}
    cc={n:mid(c(2*u0+n)/c0) for n in sorted(set(a+b for a,b in pairs))}
    C=arb_mat(len(pairs),len(T))
    for j,t in enumerate(T):
        for p in pr(t): k=(min(p),max(p)); C[pi[k],j]=C[pi[k],j]+cc[sum(p)]
    def rows(pts):
        W=arb_mat(len(pts),len(pairs))
        for q,(l,ta) in enumerate(pts):
            x=arb(l-1)/2; eta=arb(ta)/2; e=eta*eta; X=x*(x+hd); g=acb(1); G={m0:g}
            for i in range(m0,idx[-1]):
                u=u0+i; g=g*acb(X+e+u*(hd-u),eta*(hd-2*u)); g=acb(g.real.mid(),g.imag.mid()); G[i+1]=g
            v=[(G[a].conjugate()*G[b]).real for a,b in pairs]
            for i,z in enumerate(v): W[q,i]=mid(z)
        A=W*C; 
        B=arb_mat(len(pts),len(T))
        for q,(l,ta) in enumerate(pts):
            r=[mid(A[q,j]) for j in range(len(T))]; m=max(abs(z) for z in r); w=1/m
            if l==1 and ta<2: w=w/(arb(ta)**2/4)*1
            for j in range(len(T)): B[q,j]=mid(r[j]*w)
        return B
    pts=grid(0); B=rows(pts); 
    # value at (l,tau)=(1,0)
    g=arb(1); G={m0:g}
    for i in range(m0,idx[-1]): u=u0+i; g=mid(g*u*(hd-u)); G[i+1]=g
    z=[mid(sum(cc[a+b]*G[a]*G[b] for a,b in pr(t))) for t in T]; p=max(range(len(T)),key=lambda j:float(abs(z[j]).log()) if z[j]!=0 else -1e9)
    keep=[j for j in range(len(T)) if j!=p]; N=arb_mat(len(T),len(keep))
    for k,j in enumerate(keep): N[j,k]=arb(1); N[p,k]=mid(-z[j]/z[p])
    B=B*N; fine=grid(1); F=rows(fine)*N; n=len(keep)
    out=None
    for it in range(rounds):
        Gm=B.transpose()*B; S=[[mid(Gm[i,j]) for j in range(n)] for i in range(n)]
        dscale=[1/S[i][i].sqrt() for i in range(n)]
        S=[[mid(S[i][j]*dscale[i]*dscale[j]) for j in range(n)] for i in range(n)]; act=list(range(n)); order=[]; R=[]
        diag=[S[i][i] for i in range(n)]
        while act:
            j=max(act,key=lambda q:float(diag[q])); 
            if float(diag[j])<1e-60: break
            w=diag[j].sqrt(); row=[arb(0)]*n; row[j]=mid(w); act.remove(j)
            for l in act:
                x=S[j][l]
                for rr in R: x-=rr[j]*rr[l]
                row[l]=mid(x/w); diag[l]=mid(diag[l]-row[l]*row[l])
            order.append(j); R.append(row)
        m=len(order); Ri=arb_mat(m,m,[R[a][order[b]] if b>=a else arb(0) for a in range(m) for b in range(m)]).inv()
        Tn=arb_mat(n,m)
        for b in range(m):
            for a in range(m): Tn[order[a],b]=mid(Ri[a,b]*dscale[order[a]])
        U_=B*Tn; nr=B.nrows(); U=np.array([[float(U_[i,j]) for j in range(m)] for i in range(nr)])*np.sqrt(nr)
        UF_=F*Tn; UF=np.array([[float(UF_[i,j]) for j in range(m)] for i in range(F.nrows())])*np.sqrt(nr)
        for meth,tl in (('highs-ds',90),('highs-ipm',300)):
            res=linprog(np.r_[np.zeros(m),-1.],A_ub=np.hstack([-U,np.ones((nr,1))]),b_ub=np.zeros(nr),bounds=[(-1,1)]*m+[(-10,10)],method=meth,options=dict(time_limit=tl))
            if res.x is not None and res.status==0: break
        if res.x is None: print(f'   (s,d)=({s},{d}) M={M}: LP time limit',flush=True); return None
        g=UF@res.x[:-1]; i=int(g.argmin()); out=(-res.fun,g.min())
        if verbose: print(f'   (s,d)=({s},{d}) codim {d-s} M={M} sh={sh}: rank {m}/{n}, LP margin {-res.fun:+.3e}; test set min {g.min():+.3e} at (l,tau)=({fine[i][0]},{fine[i][1]:.2f}), median {np.median(g):.2e} [{time.time()-t0:.0f}s]',flush=True)
        if -res.fun<=1e-9 or g.min()>0: break
        bad=[int(q) for q in np.argsort(g)[:300] if g[q]<0.3*(-res.fun)]
        nb=arb_mat(nr+len(bad),n)
        for a in range(nr):
            for b in range(n): nb[a,b]=B[a,b]
        for k,q in enumerate(bad):
            for b in range(n): nb[nr+k,b]=F[q,b]
        B=nb
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        s,d,M=a.split(','); run(Fr(s) if '/' in s else int(s),int(d),int(M))
