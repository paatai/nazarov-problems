# Curated by Paata Ivanisvili
# N056, numerical test [no proof]: may the other homogeneous odd kernels help? s=2H-1.
# Kernels B=VL (class (K1),(K2) of targets/riesz-null-forms-integer/constructor_A.md, powers of D/(PQR) up to K) whose vertex sum is a combination
# sum_m c_m Sym((PQ)^{-(s+m)/2} C^m), m=1,3,..,2K+1 odd, c_m real and free (these are the forms of the homogeneous kernels with odd polynomials of the angle).
# Conditions on the coefficients of C^n (d=inf: every dimension at once) or on the degrees l (finite d):  >= margin for even n (or n=0 only), >= 0 for odd n.
# usage: python3 lp_homog.py H:K[:d] ...
import os, sys, time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.','../../../targets/riesz-null-forms-integer/code_A/search')); sys.dont_write_bytecode=True
import numpy as np, flint
from fractions import Fraction as Fr
from full import Lbasis, Vx, symsum, lp_add, lp_mul
from lpfull import matrix, orth, arb
from scipy.optimize import linprog
def Tm(H,m):
    C={(1,0,0):1,(0,1,0):1,(0,0,1):-1}; q={(-((m-1)//2),-((m-1)//2),H):1}
    for _ in range(m): q=lp_mul(q,C)
    return q
def forms(H,K,extra):
    B=Lbasis(H,K); S=[symsum(Vx(L,H)) for _,L,_ in B]+[symsum(Tm(H,m)) for m in extra]
    keys=sorted(set(k for s in S for k in s)); idx={k:i for i,k in enumerate(keys)}; n=len(S)
    M=flint.fmpq_mat(len(keys)+K+1,n)
    for j,s in enumerate(S):
        for k,v in s.items(): M[idx[k],j]=flint.fmpq(v)
        if j<len(B): M[len(keys)+B[j][0][0],j]=flint.fmpq(B[j][2])
    R,rank=M.rref(); piv=[]
    for i in range(rank):
        for j in range(n):
            if R[i,j]!=0: piv.append(j); break
    sols=[]
    for f in [j for j in range(n) if j not in piv]:
        x=[flint.fmpq(0)]*n; x[f]=flint.fmpq(1)
        for i,p in enumerate(piv): x[p]=-R[i,f]
        L={}
        for j in range(len(B)):
            if x[j]!=0: L=lp_add(L,{k:v*Fr(int(x[j].p),int(x[j].q)) for k,v in B[j][1].items()})
        if L: sols.append(L)
    allk=sorted(set(k for L in sols for k in L)); M2=flint.fmpq_mat(len(sols),len(allk))
    for i,L in enumerate(sols):
        for k,v in L.items(): v=Fr(v); M2[i,allk.index(k)]=flint.fmpq(v.numerator,v.denominator)
    R2,rk=M2.rref(); return [{allk[j]:Fr(int(R2[i,j].p),int(R2[i,j].q)) for j in range(len(allk)) if R2[i,j]!=0} for i in range(rk)]
es=sorted(set([0.0]+[round(10**k,8) for k in np.arange(-2,6.01,.3)]+[0.5*j for j in range(1,14)])); ns=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,17,20,25,32,45,70,120,300,2000]
P=[(n,Fr(e).limit_denominator(10**8)) for n in ns for e in es if not (n==1 and e==0)]
for spec in sys.argv[1:]:
    a=[int(z) for z in spec.split(':')]; H,K=a[0],a[1]; d=a[2] if len(a)>2 else None; t0=time.time()
    for name,extra in (('Riesz kernel only',[1]),('all odd homogeneous kernels',list(range(1,2*K+2,2)))):
        F=forms(H,K,extra); rows=[r[1:] for r in matrix(H,d,K,P,F)]; N=len(rows); Q,_=orth([[arb(0)]+r for r in rows]); m=len(Q)
        A=np.array([[float(q[i].mid()) for q in Q] for i in range(N)])*np.sqrt(N); out=[]
        for w in (np.array([float(p[0]!=1) for p in P]),np.array([float(p[0]==0) for p in P])):
            r=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.c_[-A,w],b_ub=np.zeros(N),bounds=[(-1,1)]*m+[(None,None)],method='highs-ds',options={'time_limit':200}); out.append(-r.fun if r.x is not None else float('nan'))
        print(f's={2*H-1} d={d or "inf"} K={K} forms={len(F)} {name}: margin (all n != 1) {out[0]:.2e}, (n=0 only) {out[1]:.2e}  [{time.time()-t0:.0f}s]',flush=True)
