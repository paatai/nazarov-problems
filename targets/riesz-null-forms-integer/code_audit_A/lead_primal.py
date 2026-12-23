# Hostile audit A, Section 7.3: linear programme for kernels B=V(L_0+sum c_e e) in dimension infinity (floating point; evidence only, not a proof).
# Unknowns: null forms with exponents u,v in {0} or >=1/2 in the lattice h*Z, (D/(PQR))^k, k<=K; vertex sum fixed (exact null space over Q).
# Maximize t such that m_n(tau) >= t*(natural size) on a grid of (n,tau), and the leading form at infinity >= DELTA*sin(phi)^(2K); multipliers in 300 bits.
# The solution is tested on about 8000 other points (n and tau up to 10^12); violated points are added (at most 6 rounds).
# Results of the audit (lead_primal.out). usage: lead_primal.py s K h bound [DELTA]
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
    def __init__(s,sv,K,lat,pts,phis):
        H=s.H=Fr(sv+1)/2; s.sv=sv; s.K=K; s.pts=pts; t0=time.time()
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
        s.nphi=len(phis); s.M=s.matrix(pts,phis); print(f'   matrix {s.M.nrows()}x{s.M.ncols()} [{time.time()-t0:.0f}s]',flush=True)
    def matrix(s,pts,phis):
        H=s.H; us=sorted(set(z for b in s.bet for k in b for z in k)); terms=sorted(set(k for b in s.bet for k in b)); rg={}
        for (u,v) in terms: rg[(u,v)]=arb(fq(u+v-1)).rgamma()
        gH=arb(fq(H-1)).gamma(); rows=[]
        T={k:i for i,k in enumerate(terms)}; C=flint.arb_mat(len(terms),len(s.el))
        for j,b in enumerate(s.bet):
            for k,x in b.items(): C[T[k],j]=arb(fq(x))
        nr=len(pts)+len(phis); W=flint.arb_mat(nr,len(terms)); r=0
        for n,ta in pts:
            x=arb(n-1)/2
            if True:
                eta=arb(ta)/2; e=eta*eta; g0=acb(x,eta).lgamma(); g={u:(acb(x+arb(fq(u)),eta).lgamma()-g0).exp() for u in us}
                sc=gH/(eta*(x*x+e+1)**(arb(fq(H-1))/2))
                # Im[Gamma(x+v-i eta)Gamma(x+u+i eta)]/|Gamma(x+i eta)|^2 = Im[conj(g_v) g_u]
                for (u,v),i in T.items(): W[r,i]=(g[u]*g[v].conjugate()).imag*rg[(u,v)]*sc
                r+=1
        top=max(u+v for u,v in terms)
        for ph in phis:
            for (u,v),i in T.items(): W[r,i]=(arb(fq(u-v))*arb(ph)).sin()*rg[(u,v)]*gH/arb(ph).sin()**(1+2*s.K) if u+v==top else arb(0)
            r+=1
        return W*C
    def solve(s,zb=1e3,tol=1e-26,rel=None):
        t0=time.time(); r=len(s.N); Nm=flint.arb_mat(len(s.el),r+1)
        for j,c in enumerate(s.N):
            for i,x in enumerate(c): Nm[i,j]=arb(x)
        for i,x in enumerate(s.cp): Nm[i,r]=arb(x)
        P=s.M*Nm; nr=P.nrows()
        f=lambda a: mpfr(a.mid().str(80,radius=False)) if a!=0 else mpfr(0)
        A=np.array([[f(P[i,j]) for j in range(r+1)] for i in range(nr)],dtype=object); v0=A[:,r].copy(); A=A[:,:r]
        # rows grow like rho^K sin(phi)^(2K) relative to the natural size; divide the inequality by this factor
        sc=np.ones(nr)
        for i_,(n,ta) in enumerate(s.pts):
            r2=((n-1)/2)**2+(ta/2)**2; sc[i_]=1+r2**(s.K/2)*((ta/2)**2/r2)**s.K
        A=A/np.array([mpfr(float(q)) for q in sc],dtype=object)[:,None]; v0=v0/np.array([mpfr(float(q)) for q in sc],dtype=object)
        # modified Gram-Schmidt with column pivoting by remaining norm
        nm=[gmpy2.sqrt((A[:,j]*A[:,j]).sum()) for j in range(r)]; zero=[not (x>1e-60) for x in nm]; nm=[mpfr(1) if z else x for x,z in zip(nm,zero)]; A=A/np.array(nm,dtype=object)[None,:]; Q=[];Rm=np.zeros((r,r),dtype=object); act=list(range(r)); order=[]
        nrm2=[mpfr(0) if z else mpfr(1) for z in zero]
        while act:
            j=max(act,key=lambda q:nrm2[q])
            w=gmpy2.sqrt((A[:,j]*A[:,j]).sum())
            if w<tol:
                if nrm2[j]>tol: nrm2[j]=mpfr(0); continue
                break
            q=A[:,j]/w; act.remove(j); order.append(j); k=len(Q); Rm[k,j]=w; Q.append(q)
            for l in act:
                h=(q*A[:,l]).sum(); Rm[k,l]=h; A[:,l]=A[:,l]-h*q; nrm2[l]=nrm2[l]-h*h
                if nrm2[l]<1e-10: nrm2[l]=(A[:,l]*A[:,l]).sum()
        U=np.array([[float(x) for x in q] for q in Q]).T; v=np.array([float(x) for x in v0]); m=U.shape[1]
        s.rank=m; one=1/sc; one[nr-s.nphi:]=0
        res=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.hstack([-U,one[:,None]]),b_ub=v-np.r_[np.zeros(nr-s.nphi),np.full(s.nphi,DELTA)],bounds=[(-zb,zb)]*m+[(-50,50)],method='highs-ds',options=dict(time_limit=900))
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

def toarb(y):
    a,b=y.as_integer_ratio(); return arb(fmpq(int(a),int(b)))
def points(level):
    """level 0: grid of the programme, level 1: test set; n and tau up to 10^12 (geometric), because the coefficients are large"""
    P=[]; f=[1.0,.5][level]
    small=np.concatenate([[1e-3,.02],np.arange(.05,3,.09*f),np.arange(3,9,.3*f),np.arange(9,24,1.0*f),np.geomspace(24,1e12,int(48/f))])
    for n in range(0,14 if level==0 else 20): P+=[(n,float(t)) for t in small]
    ns=[]; z=14.0 if level==0 else 20.0
    while z<1e12: ns+=[int(z)]+([int(z)+1] if z<200 else []); z*=((1.3 if z<5000 else 1.9) if level==0 else (1.17 if z<5000 else 1.5))
    ph=np.concatenate([[.0015,.005,.012,.03,.06],np.linspace(.1,1.47,int(18/f)),[1.5,1.53,1.55,1.565]])
    for n in sorted(set(ns)):
        t=list(n*np.tan(ph))+([1e-3,.1]+list(np.arange(.3,9,.45*f)) if n<60 else [1e-3,.3,1.,2.5,5.] if n<3000 else [])
        P+=[(n,float(q)) for q in sorted(t)]
    return P
DELTA=float(sys.argv[5]) if len(sys.argv)>5 else 0.02
if __name__=='__main__':
    sv=int(sys.argv[1]); K=int(sys.argv[2]); h=Fr(sys.argv[3]); zb=float(sys.argv[4]); H=Fr(sv+1)/2
    lat=[Fr(0)]+[h*i for i in range(1,int((H+K)/h)+1) if h*i>=Fr(1,2)]
    pts=points(0); ph=[float(q) for q in np.r_[np.linspace(.002,.06,20),np.linspace(.065,np.pi/2-.002,330)]]; fine=points(1); ph2=[float(q) for q in np.linspace(.0027,np.pi/2-.0011,1511)]
    print(f's={sv} K={K} h={h}: {len(pts)} points, test set {len(fine)}',flush=True)
    P=Prob(sv,K,lat,pts,ph); t0=time.time(); Mf=P.matrix(fine,ph2); print(f'   test matrix [{time.time()-t0:.0f}s]',flush=True)
    for it in range(6):
        r=P.solve(zb=zb)
        if r.x is None: break
        y=P.coeffs(); c=[arb(a) for a in P.cp]
        for yj,Nj in zip(y,P.N):
            yy=toarb(yj)
            for i,a in enumerate(Nj):
                if a!=0: c[i]=c[i]+yy*arb(a)
        cv=flint.arb_mat(len(c),1,c); w=Mf*cv; a=np.array([float(w[i,0].mid()) for i in range(w.nrows())]); g=a[:len(fine)]; t=-r.fun
        i=int(g.argmin()); U_,v_=P.QR[3],P.QR[4]; vv=v_+U_@r.x[:-1];  print(f'   round {it}: margin on the grid {t:+.4f}; test set: min {g.min():+.4f} at (n,tau)=({fine[i][0]},{fine[i][1]:.3f}); leading form min {a[len(fine):].min():.3g}; largest coefficient {max(abs(float(x.mid())) for x in c):.2e}',flush=True)
        bad=[q for q in np.argsort(g)[:1500] if g[q]<t-abs(t)*.05-1e-3]
        if not bad or g.min()>0.5*t>0: break
        new=[fine[q] for q in bad][:700]; old=P.M; nold=len(P.pts); P.pts=P.pts+new
        add=flint.arb_mat(len(new),old.ncols(),[Mf[int(q),j] for q in bad[:700] for j in range(old.ncols())])
        M=flint.arb_mat(old.nrows()+len(new),old.ncols())
        L=[[old[i,j] for j in range(old.ncols())] for i in range(nold)]+[[add[i,j] for j in range(old.ncols())] for i in range(len(new))]+[[old[i,j] for j in range(old.ncols())] for i in range(nold,old.nrows())]
        P.M=flint.arb_mat(len(L),old.ncols(),[x for row in L for x in row])
