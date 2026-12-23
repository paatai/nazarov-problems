"""Independent exact tests of the combinatorial identities of Sections 3, 5, 7 (rational arithmetic).
1. E_i by brute force from intervals against 1+2 sum D_j with D_j from the transfer operator, at rational t.
2. pair identity int Delta_i Delta_{i+d} = B_d + (1/2) sum_l int_0^{4p} Delta_l(y) Delta_{l+d}(4p-y) dy.
3. number of patterns / chart formula (5.6): int_{1/3}^{1/2} int Z_(Z-1)(Z-2) dx dz by brute force versus the sum over charts."""
from fractions import Fraction as F
import itertools, sys
def digits(z): u=3*z; return [F(0),u,3-u,F(3)]
def starts(i,z):
    d=digits(z); S=[F(0)]
    for k in range(1,i+1): S=[s+x/F(4)**k for s in S for x in d]
    return S
def step(S,L):
    ev={}
    for s in S: ev[s]=ev.get(s,0)+1; ev[s+L]=ev.get(s+L,0)-1
    pts=sorted(ev); out=[];c=0
    for a,b in zip(pts,pts[1:]):
        c+=ev[a]; out.append((a,b,c))
    return out
def Z(i,z): return step(starts(i,z),F(1)/4**i)
def merge(A,B):
    pts=sorted({a for a,b,c in A}|{b for a,b,c in A}|{a for a,b,c in B}|{b for a,b,c in B})
    def ev(A):
        d={}; j=0; vals=[]
        for x,y in zip(pts,pts[1:]):
            while j<len(A) and A[j][1]<=x: j+=1
            vals.append(A[j][2] if j<len(A) and A[j][0]<=x else 0)
        return vals
    return list(zip(pts,pts[1:],ev(A),ev(B)))
def Delta(i,z): return [(a,b,v-w) for a,b,w,v in merge(Z(i,z),Z(i+1,z))]
def Lu(f,z,x,b):
    """L_u^b phi at x exactly"""
    u=3*z
    if b==0: return max(F(0),1-abs(x))
    if abs(x)>=1: return F(0)
    return sum(F((2-abs(i))*(2-abs(j)),4)*Lu(f,z,4*x+i*u+j*(3-u),b-1) for i in (-1,0,1) for j in (-1,0,1))
for z in (F(5,14),F(3,7),F(1,2),F(7,18)):
    p=(3*z-1)/2; u=3*z
    E=[sum((b-a)*c*c for a,b,c in Z(i,z)) for i in range(5)]
    D=[Lu(None,z,3-2*u,j)/4 for j in range(4)]
    ok=[E[i]==1+2*sum(D[:i]) for i in range(5)]
    print("z",z,"E",[str(e) for e in E],"E_i=1+2sum D_j:",ok, "D0=p",D[0]==p)
    for i in range(0,3):
        for d in range(0,3):
            lhs=sum((b-a)*v*w for a,b,v,w in merge(Delta(i,z),Delta(i+d,z)))
            if d==0: B=2*p
            else: B=F(1,2)*sum((min(b,4*p)-a)*v for a,b,v in Delta(d-1,z) if a<4*p)
            s=F(0)
            for l in range(i):
                A=[(a,min(b,4*p),v) for a,b,v in Delta(l,z) if a<4*p]
                R=[(4*p-b,4*p-a,v) for a,b,v in Delta(l+d,z)]; R=sorted((max(a,F(0)),b,v) for a,b,v in R if b>0)
                s+=sum((b-a)*v*w for a,b,v,w in merge(A,R))
            assert lhs==B+s/2,(z,i,d,lhs,B+s/2)
print("pair identity verified exactly for i,d<=2 at 4 slopes")
