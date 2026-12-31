# Curated by Paata Ivanisvili
# Orders s = 5, 7, 9, 11, 13 (H=(s+1)/2) from scratch: own kernels B=VL, L=sum_{k<=K}(D/(PQ))^k sum beta_k(u,v)(P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v},
# integers u>v>=0, u+v<=H+k; K=0 for s<=11, K=2 for s=13.
# (1) exact solution set of the vertex sum (A1) and of sum_u beta_k(u,0)=0 for each k (bounds (A2), Lemma 3 of the text); (2) linear programme (floating point) for the margin; (3) rounding inside the
# solution set; (4) exact proof of n! m_n = tau eta |Gamma(x_n-K+i eta)|^2 Pi(n,e), Pi>0 for all integers n>=0 and all e=eta^2>=0: Sturm sequences in e for n<n0;
# for n>=n0 z=1/n in [0,1/n0], e=n^2 t/(1-t), t in [0,1): polynomial in (z,t), Bernstein coefficients in exact arithmetic (charts t=kappa z, z=mu t if K>0). No file of the project is read.
import numpy as np
from fractions import Fraction as Fr
from collections import defaultdict
from scipy.optimize import linprog
import phi
from kernel import *
def Pi_of(B,H2,K):                               # polynomial in (X,e), X=x_n-K; from formula (*) only
    phi.SHIFT=H2//2+K; T1,T2=phi.split(phi.bi(B,(0,0))); assert not T2
    return scal(Fr(1,4),phi.dive(T1))            # (1/2) of (*) and 1/(2e) from tau*eta=2e
def rref(M):
    M=[r[:] for r in M]; piv=[]; r=0; nc=len(M[0])
    for c in range(nc):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; t=M[r][c]; M[r]=[x/t for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]: t=M[i][c]; M[i]=[x-t*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    return M[:r],piv
def to_n(F,K):                                   # X=(n-1)/2-K -> polynomial in (n,e)
    from math import comb
    h=defaultdict(Fr)
    for (i,j),x in F.items():
        for p in range(i+1): h[p,j]+=x*comb(i,p)*Fr(-1-2*K)**(i-p)/Fr(2)**i
    return {m:x for m,x in h.items() if x}
def shift_n(F,n0):
    from math import comb
    h=defaultdict(Fr)
    for (i,j),x in F.items():
        for p in range(i+1): h[p,j]+=x*comb(i,p)*Fr(n0)**(i-p)
    return {m:x for m,x in h.items() if x}
def sturm_pos(c):                                # polynomial sum c_j e^j > 0 on [0,oo): exact (Sturm)
    c=c[:]
    while c and not c[-1]: c.pop()
    if not c or c[0]<=0 or c[-1]<=0: return False
    def rem(a,b):
        a=a[:]
        while len(a)>=len(b):
            t=a[-1]/b[-1]
            for i in range(len(b)): a[len(a)-len(b)+i]-=t*b[i]
            a.pop()
            while a and not a[-1]: a.pop()
        return a
    S=[c,[j*x for j,x in enumerate(c)][1:]]
    while S[-1]:
        r=rem(S[-2],S[-1]); S.append([-x for x in r])
    S=[p for p in S if p]; sg=lambda L:sum(1 for a,b in zip(L,L[1:]) if a*b<0)
    return sg([p[0] for p in S if p[0]])-sg([p[-1] for p in S])==0
def bern_pos(G,z1,t1):                           # G(z,t)=sum g[a,b] z^a t^b > 0 on [0,z1]x[0,t1]: exact, adaptive Bernstein
    from math import comb
    Ka=max(a for a,_ in G); Kb=max(b for _,b in G); st=[(Fr(0),Fr(z1),Fr(0),Fr(t1))]; cnt=0
    while st:
        a0,a1,b0,b1=st.pop(); cnt+=1; c=[[Fr(0)]*(Kb+1) for _ in range(Ka+1)]
        if cnt>4000: return None
        for (a,b),x in G.items():
            for p in range(a+1):
                u=x*comb(a,p)*a0**(a-p)*(a1-a0)**p
                for q in range(b+1): c[p][q]+=u*comb(b,q)*b0**(b-q)*(b1-b0)**q
        ok=True
        for i in range(Ka+1):
            for j in range(Kb+1):
                v=sum(Fr(comb(i,p)*comb(j,q),comb(Ka,p)*comb(Kb,q))*c[p][q] for p in range(i+1) for q in range(j+1))
                if v<=0: ok=False; break
            if not ok: break
        if ok: continue
        if c[0][0]<=0: return None
        if (a1-a0)*t1>=(b1-b0)*z1: m=(a0+a1)/2; st+=[(a0,m,b0,b1),(m,a1,b0,b1)]
        else: m=(b0+b1)/2; st+=[(a0,a1,b0,m),(a0,a1,m,b1)]
    return cnt
def large_n(F,n0,K):                             # Pi(n,e)>0 for all real n>=n0, e>=0
    from math import comb
    D=max(i+2*j for i,j in F); J=max(j for _,j in F); G=defaultdict(Fr)
    for (i,j),x in F.items():
        for q in range(J-j+1): G[D-i-2*j,j+q]+=x*comb(J-j,q)*(-1)**q
    G={m:x for m,x in G.items() if x}; w=min(a+b for a,b in G)
    if w==0: return bern_pos(G,Fr(1,n0),1)
    c1={(a+b-w,b):x for (a,b),x in G.items()}; c2={(a,a+b-w):x for (a,b),x in G.items()}      # t=kappa z ; z=mu t
    r1=bern_pos(c1,Fr(1,n0),1); r2=bern_pos(c2,1,1) if r1 else None
    return (r1+r2) if r1 and r2 else None
def order(s,K,den0=1):
    H2=s+1; H=H2//2; prs=[(k,u,v) for k in range(K+1) for u in range(1,H+k+1) for v in range(u) if u+v<=H+k]
    Bs=[V(L_of([(k,2*u,2*v,Fr(1))]+[(kk,2,0,Fr(0)) for kk in range(K+1)],H2)) for k,u,v in prs]; VS=[vertex_sum(b) for b in Bs]; rhs=scal(2*(s-1),p_s(H2))
    mons=sorted({m for f in VS+[rhs] for m in f}); rows=[[f.get(m,Fr(0)) for f in VS]+[rhs.get(m,Fr(0))] for m in mons]
    rows+=[[Fr(int(v==0 and k==kk)) for k,u,v in prs]+[Fr(0)] for kk in range(K+1)]
    R_,piv=rref(rows); N=len(prs); assert N not in piv; free=[c for c in range(N) if c not in piv]; b0=[Fr(0)]*N
    for r,c in zip(R_,piv): b0[c]=r[N]
    ns=[]
    for f in free:
        z=[Fr(0)]*N; z[f]=Fr(1)
        for r,c in zip(R_,piv): z[c]=-r[f]
        ns.append(z)
    PB=[to_n(Pi_of(b,H2,K),K) for b in Bs]; D=max(i+2*j for F in PB for i,j in F)
    def ev(F,n,e): return sum(float(x)*n**i*e**j for (i,j),x in F.items())
    def wt(n,e):
        y=1+n*n/4+e; base=(y**((D-2*K)/2) if (D-2*K)%2==0 else y**((D-2*K-1)/2)*(1+n/2))
        return base*(y**.5+e)**K
    pts=[(n,e) for n in list(range(0,16))+[18,22,27,33,45,60,80,120,200,400,1500,10**4,10**5] for e in np.concatenate([[0],np.geomspace(.003,1e11,150)])]
    A=[];b=[]
    for n,e in pts:
        w=wt(n,e); col=[ev(F,n,e)/w for F in PB]
        A.append([-sum(float(z[i])*col[i] for i in range(N)) for z in ns]+[1.0]); b.append(sum(float(b0[i])*col[i] for i in range(N)))
    for it in range(12):                         # refine the grid where the current solution is too small
        r=linprog([0]*len(ns)+[-1],A_ub=A,b_ub=b,bounds=[(-1e5,1e5)]*len(ns)+[(None,1)],method='highs'); marg=r.x[-1]; assert marg>0,(s,K,marg)
        be=[float(b0[i])+sum(r.x[k]*float(ns[k][i]) for k in range(len(ns))) for i in range(N)]; F=defaultdict(float)
        for i in range(N):
            for m,x in PB[i].items(): F[m]+=be[i]*float(x)
        new=[]; mn=9
        for n in list(range(0,60))+[int(1.15**k) for k in range(30,85)]:
            E=np.concatenate([[0],np.geomspace(1e-3,1e4*max(n,1)**2,700)]); val=sum(x*float(n)**i*E**j for (i,j),x in F.items())/np.array([wt(n,e) for e in E]); k=int(np.argmin(val)); mn=min(mn,val[k])
            if val[k]<.7*marg: new.append((n,E[k]))
        if not new: break
        for n,e in new:
            w=wt(n,e); col=[ev(FF,n,e)/w for FF in PB]
            A.append([-sum(float(z[i])*col[i] for i in range(N)) for z in ns]+[1.0]); b.append(sum(float(b0[i])*col[i] for i in range(N)))
    if K: print('   LP after refinement: margin %.4g, minimum on the fine grid %.4g, %d constraints'%(marg,mn,len(A)),flush=True)
    for den in [d for d in (1,2,4,8,16,64,256,1024,10**4,10**6,10**9) if d>=den0]:
        t=[Fr(round(x*den),den) for x in r.x[:-1]]; be=[b0[i]+sum(t[k]*ns[k][i] for k in range(len(ns))) for i in range(N)]; F=defaultdict(Fr)
        for i in range(N):
            for m,x in PB[i].items(): F[m]+=be[i]*x
        F={m:x for m,x in F.items() if x}
        J=max(j for _,j in F); row=lambda n:[sum(x*Fr(n)**i for (i,jj),x in F.items() if jj==j) for j in range(J+1)]
        n0=12
        if not all(sturm_pos(row(n)) for n in range(n0)): continue
        cnt=large_n(F,n0,K)
        if cnt: break
    else: raise SystemExit('order %d: no certificate found, margin %g'%(s,marg))
    B=V(L_of([(k,2*u,2*v,x) for (k,u,v),x in zip(prs,be) if x],H2)); assert not add(vertex_sum(B),scal(-2*(s-1),p_s(H2)))
    assert all(sum(x for (k,u,v),x in zip(prs,be) if v==0 and k==kk)==0 for kk in range(K+1)) and to_n(Pi_of(B,H2,K),K)==F
    print('order %2d (K=%d): %d pairs, %d free parameters, LP margin %.4g, common denominator %d, nonzero beta: %d'%(s,K,N,len(ns),marg,den,sum(1 for x in be if x)))
    if N<=20: print('          beta =',{p[1:]:str(x) for p,x in zip(prs,be) if x})
    print('          vertex sum = %d p_%d exactly; Pi>0: n<%d by Sturm sequences in e, n>=%d by %d Bernstein rectangles. PROVED for all n>=0, eta.'%(2*(s-1),s,n0,n0,cnt),flush=True)
if __name__=='__main__':
    print('Curated by Paata Ivanisvili')
    import sys
    for s,K in (((5,0),(7,0),(9,0),(11,0),(13,2)) if len(sys.argv)<2 else ((int(sys.argv[1]),int(sys.argv[2])),)): order(s,K)
