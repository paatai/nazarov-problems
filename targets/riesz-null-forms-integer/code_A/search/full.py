# Curated by Paata Ivanisvili
"""Full class of null forms with vanishing t-mean:  N_x = V_x(L_x), L_x = sum_{u>v} beta(u,v) [P^{u-H}Q^{v-H}-Q^{u-H}P^{v-H}] R^{w-H+1}, u+v+w=H.
Multiplier: tau * sum beta(u,v) E(u,v) * const.  Conditions: vertex sum zero; growth; local.
L_x=(P-Q) W/((PQ)^H R^{H-1}), W = sum_{k<=K} (D/e3)^k W_k, W_k symmetric in P,Q, homogeneous of degree H-1+k, W_k(1,0,1)=0 (k>=0)."""
from fractions import Fraction as Fr
import sympy as sp, itertools
import flint
def lp_add(a,b,c=1):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,0)+c*v
        if r[k]==0: del r[k]
    return r
def lp_mul(a,b):
    r={}
    for k,v in a.items():
        for l,w in b.items():
            m=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); r[m]=r.get(m,0)+v*w
    return {k:v for k,v in r.items() if v!=0}
D={(2,0,0):1,(0,2,0):1,(0,0,2):1,(1,1,0):-2,(0,1,1):-2,(1,0,1):-2}
PmQ={(1,0,0):1,(0,1,0):-1}
def Lbasis(H,K):
    """list of Laurent polynomials Lt = L_x (PQR)^H = (P-Q) W R  (exponents (u,v,w'), w'=w+1, sum H+1); W ranges over a spanning set (growth condition not yet imposed); returns also growth functional"""
    out=[]
    for k in range(K+1):
        Dk={(0,0,0):1}
        for _ in range(k): Dk=lp_mul(Dk,D)
        Dk={(a-k,b-k,c-k):v for (a,b,c),v in Dk.items()}
        deg=H-1+k
        for c in range(deg+1):
            m=deg-c
            for i in range(m//2+1):
                j=m-i                                   # P^i Q^j + P^j Q^i, times R^c
                W={(i,j,c):1,(j,i,c):1} if i!=j else {(i,i,c):1}
                g=(1 if i==0 else 0)                    # W_k(1,0,1) (value at P=1,Q=0,R=1): only monomials with Q^0
                L=lp_mul(lp_mul(PmQ,lp_mul(W,Dk)),{(0,0,1):1})
                out.append(((k,i,j,c),L,g))
    return out
def Vx(L,H):
    """V_x applied to L (PQR)^{-H}; result times (PQR)^H.  V_x=P dP - Q dQ + (P-Q) dR"""
    r={}
    for (a,b,c),v in L.items():
        # exponents a-H,b-H,c-H
        for key,co in (((a,b,c),(a-b)),((a+1,b,c-1),(c-H)),((a,b+1,c-1),-(c-H))):
            if co: r[key]=r.get(key,0)+v*co
    return {k:v for k,v in r.items() if v!=0}
def symsum(N):
    """N_x+N_y+N_z ; x: (P,Q|R), P=|xy|^2,Q=|xz|^2,R=|yz|^2. N_y: marked vertex y, others x,z : (P,R|Q); N_z: (Q,R|P)"""
    r={}
    for (a,b,c),v in N.items():
        for key in ((a,b,c),(a,c,b),(c,a,b)):   # exponents of (P,Q,R)
            r[key]=r.get(key,0)+v
    return {k:v for k,v in r.items() if v!=0}
def nullspace_forms(H,K):
    B=Lbasis(H,K); S=[symsum(Vx(L,H)) for _,L,_ in B]
    keys=sorted(set(k for s in S for k in s)); idx={k:i for i,k in enumerate(keys)}
    rows=len(keys)+K+1; M=flint.fmpq_mat(rows,len(B))
    for j,s in enumerate(S):
        for k,v in s.items(): M[idx[k],j]=flint.fmpq(v)
        M[len(keys)+B[j][0][0],j]=flint.fmpq(B[j][2])
    R,rank=M.rref(); piv=[];
    for i in range(rank):
        for j in range(len(B)):
            if R[i,j]!=0: piv.append(j); break
    free=[j for j in range(len(B)) if j not in piv]; sols=[]
    for f in free:
        x=[flint.fmpq(0)]*len(B); x[f]=flint.fmpq(1)
        for i,p in enumerate(piv): x[p]=-R[i,f]
        L={}
        for j,c in enumerate(x):
            if c!=0: L=lp_add(L,{k:v*Fr(int(c.p),int(c.q)) for k,v in B[j][1].items()})
        if L: sols.append(L)
    # remove linear dependence between different k representations: rank of L's
    allk=sorted(set(k for L in sols for k in L)); M2=flint.fmpq_mat(len(sols),max(1,len(allk)))
    for i,L in enumerate(sols):
        for k,v in L.items(): M2[i,allk.index(k)]=flint.fmpq(v.numerator,v.denominator) if isinstance(v,Fr) else flint.fmpq(v)
    R2,rk=M2.rref(); res=[]
    for i in range(rk):
        res.append({allk[j]:Fr(int(R2[i,j].p),int(R2[i,j].q)) for j in range(len(allk)) if R2[i,j]!=0})
    return res
def beta(L):
    """beta(u,v), u>v from L: coefficient of P^u Q^v R^{w+1}"""
    return {(a,b):v for (a,b,c),v in L.items() if a>b}
if __name__=="__main__":
    from ext import basis
    for H in range(3,10):
        for K in (0,1,2):
            if H+K>10: continue
            R=nullspace_forms(H,K); print(H,K,"dim full",len(R),"dim N_lambda",len(basis(H,K)),flush=True)
    H=3
    for L in nullspace_forms(3,0): print(beta(L))
