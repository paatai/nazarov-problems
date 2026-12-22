# Hostile audit A, Section 7.3: is there a positive form in dimension infinity if half-integer exponents are allowed? (numerical linear programme; not a proof)
# L = L0 + sum c_e e, e=(D/(PQR))^k (P^{u-H}Q^{v-H}R^{1+k-u-v}-swap), 0<=k<=K, u>v in {0}u{1/2,1,3/2,...}, u+v<=H+k; exact linear conditions: the vertex sum of V(L-L0) is 0; sum_u beta_k(u,v)=0 for v<1 (needed for (A2)).
# The largest margin t with m_n(tau) >= t*rho_n(tau) on a grid is computed (rho = natural size) and the solution is then tested on an independent fine grid. Multipliers in 300 bits, exact null space, orthonormalized columns.
# usage: python3 lead_primal.py s K h bound      e.g. 15 2 1/2 1e9
import numpy as np, sys, time, gmpy2
from fractions import Fraction as Fr
from math import comb
import flint
from flint import arb, acb, fmpq, fmpq_mat, ctx
from gmpy2 import mpfr
from scipy.optimize import linprog
gmpy2.get_context().precision=300; ctx.prec=300
def expandF(k,u,v,H):
    out={}; pol={(0,0,0):1}; D={(2,0,0):1,(0,2,0):1,(0,0,2):1,(1,1,0):-2,(0,1,1):-2,(1,0,1):-2}
    for _ in range(k):
        n={}
        for a,x in pol.items():
            for b,y in D.items(): key=(a[0]+b[0],a[1]+b[1],a[2]+b[2]); n[key]=n.get(key,0)+x*y
        pol=n
    for (i,j,l),x in pol.items():
        for (p,q),sg in (((u,v),1),((v,u),-1)):
            key=(p-H-k+i,q-H-k+j,1-u-v+l); out[key]=out.get(key,0)+sg*x
    return {a:b for a,b in out.items() if b!=0}
def orbitV(L):
    S={}
    def add(k,v): k=tuple(sorted(k)); S[k]=S.get(k,0)+v
    for (a,b,c),x in L.items(): add((a,b,c),x*(a-b)); add((a+1,b,c-1),x*c); add((a,b+1,c-1),-x*c)
    return {k:v for k,v in S.items() if v!=0}
def betaF(L,H): return {(a+H,b+H):x for (a,b,c),x in L.items() if a>b}
def fq(x): x=Fr(x); return fmpq(x.numerator,x.denominator)
class Prob:
    def __init__(s,sv,K,lat,ns,taus,phis):
        H=s.H=Fr(sv+1)/2; s.sv=sv; s.K=K; s.ns=ns; s.taus=taus; t0=time.time()
        el=s.el=[(k,u,v) for k in range(K+1) for u in lat for v in lat if u>v and u+v<=H+k]
        Ls=[expandF(k,u,v,H) for k,u,v in el]; O=[orbitV(L) for L in Ls]
        L0={**{}}; 
        for a,x in expandF(0,H,Fr(0),H).items(): L0[a]=L0.get(a,0)+x
        for a,x in expandF(0,Fr(1),Fr(0),H).items(): L0[a]=L0.get(a,0)-x
        o0=orbitV(L0); keys=sorted(set(z for o in O for z in o)|set(o0)); ix={z:i for i,z in enumerate(keys)}
        cons=[(k,v0) for k in range(K+1) for v0 in lat if v0<1]
        A=fmpq_mat(len(keys)+len(cons),len(el)+1)
        for j,o in enumerate(O):
            for z,v in o.items(): A[ix[z],j]=fq(v)
        for z,v in o0.items(): A[ix[z],len(el)]=fq(v)
        for i,(k,v0) in enumerate(cons):
            for j,(kk,u,v) in enumerate(el):
                if kk==k and v==v0: A[len(keys)+i,j]=fmpq(1)
        R,rk=A.rref(); piv=[]; r=0
        for i in range(rk):
            j=next(j for j in range(A.ncols()) if R[i,j]!=0); piv.append(j)
        assert len(el) not in piv,'inconsistent'
        free=[j for j in range(len(el)) if j not in piv]; s.cp=[fmpq(0)]*len(el)
        for i,j in enumerate(piv): s.cp[j]=R[i,len(el)]
        s.N=[]
        for f in free:
            c=[fmpq(0)]*len(el); c[f]=fmpq(1)
            for i,j in enumerate(piv): c[j]=-R[i,f]
            s.N.append(c)
        s.bet=[betaF(L,H) for L in Ls]; print(f'   elements {len(el)}, null space {len(free)}  [{time.time()-t0:.0f}s]',flush=True)
        s.M=s.matrix(ns,taus,phis); print(f'   matrix {s.M.nrows()}x{s.M.ncols()} [{time.time()-t0:.0f}s]',flush=True)
    def matrix(s,ns,taus,phis):
        H=s.H; us=sorted(set(z for b in s.bet for k in b for z in k)); terms=sorted(set(k for b in s.bet for k in b)); rg={}
        for (u,v) in terms: rg[(u,v)]=arb(fq(u+v-1)).rgamma()
        gH=arb(fq(H-1)).gamma(); rows=[]
        T={k:i for i,k in enumerate(terms)}; C=flint.arb_mat(len(terms),len(s.el))
        for j,b in enumerate(s.bet):
            for k,x in b.items(): C[T[k],j]=arb(fq(x))
        nr=len(ns)*len(taus)+len(phis); W=flint.arb_mat(nr,len(terms)); r=0
        for n in ns:
            x=arb(n-1)/2
            for ta in taus:
                eta=arb(ta)/2; e=eta*eta; g0=acb(x,eta).lgamma(); g={u:(acb(x+arb(fq(u)),eta).lgamma()-g0).exp() for u in us}
                sc=gH/(eta*(x*x+e+1)**(arb(fq(H-1))/2))
                # Im[Gamma(x+v-i eta)Gamma(x+u+i eta)]/|Gamma(x+i eta)|^2 = Im[conj(g_v) g_u]
                for (u,v),i in T.items(): W[r,i]=(g[u]*g[v].conjugate()).imag*rg[(u,v)]*sc
                r+=1
        top=max(u+v for u,v in terms)
        for ph in phis:
            for (u,v),i in T.items(): W[r,i]=(arb(fq(u-v))*arb(ph)).sin()*rg[(u,v)]*gH/arb(ph).sin() if u+v==top else arb(0)
            r+=1
        s.nphi=len(phis); return W*C
    def solve(s,zb=1e3,tol=1e-26,rel=None):
        t0=time.time(); r=len(s.N); Nm=flint.arb_mat(len(s.el),r+1)
        for j,c in enumerate(s.N):
            for i,x in enumerate(c): Nm[i,j]=arb(x)
        for i,x in enumerate(s.cp): Nm[i,r]=arb(x)
        P=s.M*Nm; nr=P.nrows()
        f=lambda a: mpfr(a.mid().str(80,radius=False)) if a!=0 else mpfr(0)
        A=np.array([[f(P[i,j]) for j in range(r+1)] for i in range(nr)],dtype=object); v0=A[:,r].copy(); A=A[:,:r]
        # row scaling so that rows are O(1)
        rs=np.array([max(1.0,float(max(abs(x) for x in A[i])),float(abs(v0[i]))) for i in range(nr)]); rs=np.array([1.0 if i<nr-s.nphi else rs[i] for i in range(nr)])
        # modified Gram-Schmidt with column pivoting by remaining norm
        nm=[gmpy2.sqrt((A[:,j]*A[:,j]).sum()) for j in range(r)]; A=A/np.array(nm,dtype=object)[None,:]; Q=[];Rm=np.zeros((r,r),dtype=object); act=list(range(r)); order=[]
        nrm2=[mpfr(1)]*r
        while act:
            j=max(act,key=lambda q:nrm2[q])
            w=gmpy2.sqrt((A[:,j]*A[:,j]).sum())
            if w<tol: break
            q=A[:,j]/w; act.remove(j); order.append(j); k=len(Q); Rm[k,j]=w; Q.append(q)
            for l in act:
                h=(q*A[:,l]).sum(); Rm[k,l]=h; A[:,l]=A[:,l]-h*q; nrm2[l]=nrm2[l]-h*h
                if nrm2[l]<1e-10: nrm2[l]=(A[:,l]*A[:,l]).sum()
        U=np.array([[float(x) for x in q] for q in Q]).T; v=np.array([float(x) for x in v0]); m=U.shape[1]
        s.rank=m; one=np.ones(nr); one[nr-s.nphi:]=0
        res=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.hstack([-U,one[:,None]]),b_ub=v,bounds=[(-zb,zb)]*m+[(-50,50)],method='highs-ds',options=dict(time_limit=200))
        s.res=res; s.QR=(Rm,order,nm,U,v)
        print(f'   rank {m} of {r}; LP status {res.status}, margin {(-res.fun if res.fun is not None else float("nan")):+.5f}, max|z| {np.abs(res.x[:-1]).max() if res.x is not None else None}  [{time.time()-t0:.0f}s]',flush=True)
        return res
    def coeffs(s):
        """exact rational coefficients from the LP solution"""
        Rm,order,nm,U,v=s.QR; m=len(order); z=[mpfr(float(q)) for q in s.res.x[:-1]]; y=[mpfr(0)]*len(s.N)
        for k in range(m-1,-1,-1):
            t=z[k]
            for l in range(k+1,m): t-=Rm[k,order[l]]*y[order[l]]
            y[order[k]]=t/Rm[k,order[k]]
        y=[y[j]/nm[j] for j in range(len(y))]; return y
def grid(nmax,tmax,rn=1.45,nt=22):
    ns=list(range(0,11)); z=11.0
    while z<nmax: ns+=[int(z),int(z)+1]; z*=rn
    return sorted(set(ns)),[float(q) for q in np.concatenate([[1e-3,.06,.15,.3,.5,.75,1.05],np.arange(1.4,8,.45),np.geomspace(8,tmax,nt)])]
if __name__=='__main__':
    sv=int(sys.argv[1]); K=int(sys.argv[2]); h=Fr(sys.argv[3]); zb=float(sys.argv[4]); H=Fr(sv+1)/2
    lat=[Fr(0)]+[h*i for i in range(1,int((H+K)/h)+1) if h*i>=Fr(1,2)]
    ns,ta=grid(6000,9000,rn=1.35,nt=30); ph=[float(q) for q in np.linspace(.02,np.pi/2-.02,40)]
    P=Prob(sv,K,lat,ns,ta,ph); r=P.solve(zb=zb)
    y=P.coeffs(); ctx.prec=300
    c=[arb(a) for a in P.cp]
    for yj,Nj in zip(y,P.N):
        yy=arb(str(yj)[:95])
        for i,a in enumerate(Nj):
            if a!=0: c[i]=c[i]+yy*arb(a)
    cv=flint.arb_mat(len(c),1,c); print('   largest coefficient',max(abs(float(x.mid())) for x in c))
    v=(P.M*cv); print('   on the grid: min',min(float(v[i,0].mid()) for i in range(len(ns)*len(ta))),' leading form min',min(float(v[i,0].mid()) for i in range(len(ns)*len(ta),v.nrows())))
    t0=time.time(); n2=list(range(0,40))+[int(q) for q in np.geomspace(41,4e5,60)]; t2=[float(q) for q in np.concatenate([[1e-4,.01,.03],np.arange(.08,12,.12),np.geomspace(12.3,4e5,110)])]
    M2=P.matrix(n2,t2,[float(q) for q in np.linspace(.002,np.pi/2-.002,300)]); w=M2*cv; a=np.array([float(w[i,0].mid()) for i in range(w.nrows())]); g=a[:len(n2)*len(t2)].reshape(len(n2),len(t2))
    i=np.unravel_index(g.argmin(),g.shape); print(f'   fine grid {g.shape}: min {g.min():.5f} at n={n2[i[0]]}, tau={t2[i[1]]:.4f}; leading form min {a[g.size:].min():.4g}   [{time.time()-t0:.0f}s]')
    print('   min over tau for n=0..12:',[round(float(q),4) for q in g.min(1)[:13]])
