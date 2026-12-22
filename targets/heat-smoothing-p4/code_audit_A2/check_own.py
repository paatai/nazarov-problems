# Curated by Paata Ivanisvili.
# Audit A2: independent exact check of the certificates cert_d_D.json (p=4, Gauss space, all dimensions).  Only fractions.Fraction is used.
# For each file:
#  (1) kernels: for every (l,j) the function h on {0..j} with h(j)=1, (j-t)h(t+1)+(l-2j+1+t)h(t)=0 defines H(R,R')=h(|R cap R'|) on j-subsets of {1..l};
#      checked here: H*H = mu*H with mu>0 (exact count in the association scheme).  H is symmetric, so H/mu is an orthogonal projection: H is positive semidefinite.
#      (No representation theory is needed.)
#  (2) kappa_{p,p'}(i) = sum_{R in S, R' in S'} h(|R cap R'|), |S cap S'|=i, own counting formula, compared with brute force for l<=7.
#  (3) for every orbit of patterns k=(k12,k13,k14,k23,k24,k34) under S_4: coefficient of the sum of squares = |O|*(K/2-lambda)*prod n_i!/prod k_ij!.
#  (4) every B is symmetric and positive definite (exact elimination).
import sys,json,itertools
from fractions import Fraction as F
from math import comb,factorial
P4=list(itertools.permutations(range(4))); E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; IX={e:i for i,e in enumerate(E)}
ACT=[[IX[tuple(sorted((s[a],s[b])))] for a,b in E] for s in P4]
def orbit(k): return {tuple(k[i] for i in a) for a in ACT}
_can={}
def can(k):
    if k not in _can:
        o=orbit(k); m=min(o)
        for z in o: _can[z]=(m,len(o))
    return _can[k]
C=lambda n,k: comb(n,k) if 0<=k<=n else 0
def hfun(l,j):
    h=[F(0)]*(j+1); h[j]=F(1)
    for t in range(j-1,-1,-1): h[t]=-F(j-t,l-2*j+1+t)*h[t+1]
    return h
def projection_ok(l,j):
    h=hfun(l,j); mu=None
    for s in range(max(0,2*j-l),j+1):
        v=F(0)
        for t1 in range(j+1):
            for t2 in range(j+1):
                c=sum(C(s,x)*C(j-s,t1-x)*C(j-s,t2-x)*C(l-2*j+s,j-t1-t2+x) for x in range(min(s,t1,t2)+1))
                if c: v+=c*h[t1]*h[t2]
        if s==j: mu=v
        else: pass
    if not mu>0: return False
    for s in range(max(0,2*j-l),j+1):
        v=sum(sum(C(s,x)*C(j-s,t1-x)*C(j-s,t2-x)*C(l-2*j+s,j-t1-t2+x) for x in range(min(s,t1,t2)+1))*h[t1]*h[t2] for t1 in range(j+1) for t2 in range(j+1))
        if v!=mu*h[s]: return False
    return True
_k={}
def kappa(l,j,p,q,i):
    key=(l,j,p,q,i)
    if key not in _k:
        h=hfun(l,j); r=F(0)
        for t in range(min(i,j)+1):
            n=0
            for u in range(j-t+1):
                for v in range(j-t+1): n+=C(i-t,u)*C(i-t-u,v)*C(p-i,j-t-u)*C(q-i,j-t-v)
            r+=C(i,t)*n*h[t]
        _k[key]=r
    return _k[key]
def brute(l):
    for j in range(l//2+1):
        h=hfun(l,j)
        for p in range(j,l-j+1):
            for q in range(j,l-j+1):
                seen=set(); S=frozenset(range(p))
                for Sp in itertools.combinations(range(l),q):
                    i=len(S&set(Sp)); 
                    if i in seen: continue
                    seen.add(i)
                    v=sum(h[len(set(R)&set(Rp))] for R in itertools.combinations(sorted(S),j) for Rp in itertools.combinations(Sp,j))
                    if v!=kappa(l,j,p,q,i): return False
    return True
def posdef(B):
    A=[list(r) for r in B]; n=len(A); piv=[]
    for i in range(n):
        if not A[i][i]>0: return False,None
        piv.append(A[i][i])
        for r in range(i+1,n):
            f=A[r][i]/A[i][i]
            if f:
                for c in range(i,n): A[r][c]-=f*A[i][c]
    return True,min(piv)
def check(fn,quiet=False):
    d0=json.load(open(fn)); d,D=d0['d'],d0['D']; lam=F(d0['lambda']); tot={}; pd=True; idx=True; proj=True; nb=0; sizes=[]
    for key,bl in d0['blocks'].items():
        l,j=map(int,key.split(',')); I=[tuple(z) for z in bl['index']]; B=[[F(z) for z in r] for r in bl['B']]; n=len(I); nb+=1; sizes.append(n)
        idx&= len(set(I))==n and len(B)==n and all(len(r)==n for r in B) and l>=2*j and all(B[a][b]==B[b][a] for a in range(n) for b in range(n))
        for (a,b,k) in I: idx&= d<=b<=a<=D and 0<=k<=b and a+b-2*k==l and a-k>=j and b-k>=j
        proj&=projection_ok(l,j); ok,_=posdef(B); pd&=ok
        for x,(a,b,k) in enumerate(I):
            for y,(c,e,k2) in enumerate(I):
                v=B[x][y]
                if v==0: continue
                p,q=a-k,b-k; p2,q2=c-k2,e-k2
                for i in range(max(0,p2-q),min(p,p2)+1):
                    mult=factorial(l)//(factorial(i)*factorial(p-i)*factorial(p2-i)*factorial(q-p2+i)); kk=(k,i,p-i,p2-i,q-p2+i,k2)
                    rs=(kk[0]+kk[1]+kk[2],kk[0]+kk[3]+kk[4],kk[1]+kk[3]+kk[5],kk[2]+kk[4]+kk[5]); assert rs==(a,b,c,e)
                    o=can(kk)[0]; tot[o]=tot.get(o,F(0))+v*kappa(l,j,p,p2,i)*mult
    target={}
    for n in itertools.product(range(d,D+1),repeat=4):
        if sum(n)%2: continue
        n1,n2,n3,n4=n
        for k12 in range(min(n1,n2)+1):
            for k13 in range(min(n1-k12,n3)+1):
                k14=n1-k12-k13
                if k14>n4: continue
                # k23+k24=n2-k12, k23+k34=n3-k13, k24+k34=n4-k14
                s=(n2-k12)+(n3-k13)-(n4-k14)
                if s<0 or s%2: continue
                k23=s//2; k24=n2-k12-k23; k34=n3-k13-k23
                if min(k24,k34)<0: continue
                kk=(k12,k13,k14,k23,k24,k34); o,_=can(kk); K=sum(kk); N=F(1)
                for z in n: N*=factorial(z)
                for z in kk: N/=factorial(z)
                target[o]=target.get(o,F(0))+(F(K,2)-lam)*N
    eq=set(tot)<=set(target) and all(tot.get(o,F(0))==v for o,v in target.items())
    print("%-14s d=%d D=%d lambda=%s=%.4f (lambda/d=%.4f): blocks %d (largest %d), orbits %d | index sets and symmetry %s | kernels are multiples of projections %s | orbit identities %s | positive definite %s"%(fn.split('/')[-1],d,D,lam,float(lam),float(lam)/d,nb,max(sizes),len(target),idx,proj,eq,pd),flush=True)
    return idx and proj and eq and pd
if __name__=="__main__":
    print("counting formula for kappa against enumeration, l<=7:",all(brute(l) for l in range(0,8)))
    print("ALL CERTIFICATES VALID:",all([check(f) for f in sys.argv[1:]]))
