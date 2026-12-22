# Curated by Paata Ivanisvili
# Independent control of the pentagon case (evidence only).
# All angles are multiples of 1/N (unit 180 degrees).  For every N <= Nmax and every pentagon of the two shapes
# of classes (A adjacent / not adjacent) with the parity conditions that follow from Claim 2 we compute all vertex types
# and decide by an exact integer feasibility problem whether the five corners can be used equally often, with four
# corners of the rectangle.  Then: positive side lengths with the relations of Claim 2, and the condition on the
# neighbours of a corner of the rectangle that is filled by one piece.
import sys, itertools, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def odd_part(N):
    while N%2==0: N//=2
    return N
def pure(x,N):            # x/N has an odd denominator
    return (Fr(x,N).denominator)%2==1
def par(x,N):             # parity of a pure number
    return Fr(x,N).numerator%2

def types(ang,S):
    # all non-negative integer vectors k with k.ang = S
    out=[]
    def rec(i,rest,cur):
        if i==len(ang)-1:
            if rest%ang[i]==0: out.append(tuple(cur+[rest//ang[i]]))
            return
        for k in range(rest//ang[i]+1): rec(i+1,rest-k*ang[i],cur+[k])
    rec(0,S,[])
    return out

def balanced(ang,N,extra=None):
    if N%2: return None
    c=types(ang,N//2); h=types(ang,N); f=types(ang,2*N)
    if not c: return None
    T=c+h+f
    A=np.array(T,float).T                      # 5 x types
    m=len(T)
    # sum lambda T = n(1,..,1), sum over corner types = 4, n>=0 free variable
    Aeq=np.zeros((6,m+1)); Aeq[:5,:m]=A; Aeq[:5,m]=-1; Aeq[5,:len(c)]=1
    beq=np.array([0,0,0,0,0,4.0])
    r=linprog(np.zeros(m+1),A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*(m+1),method='highs')
    return (r.status==0),c,h,f

def lengths(ang,N,shape,q_odd,r_odd):
    # sides 1..5 ccw, ang[i] = angle between side i and side i+1 (i=1..5); directions
    th=[0.0]
    for i in range(4): th.append(th[-1]+math.pi*(1-ang[i]/N))
    M=[[math.cos(t) for t in th],[math.sin(t) for t in th]]
    for row in shape: M.append(row)
    M=np.array(M,float)
    u,s,vt=np.linalg.svd(M)
    rank=(s>1e-9).sum()
    K=vt[rank:]
    if len(K)==0: return False
    # is there a positive vector in the kernel?
    k=len(K)
    r=linprog([0]*k+[-1],A_ub=np.hstack([-K.T,np.ones((5,1))]),b_ub=np.zeros(5),bounds=[(-1,1)]*k+[(None,1)],method='highs')
    return r.status==0 and -r.fun>1e-7

def run(N,verbose=True):
    res=[]
    cnt=[0,0,0,0]
    R=range(1,N)
    P=[x for x in R if pure(x,N)]; Q=[x for x in R if not pure(x,N)]
    # shape I: A={1,2} adjacent; corners p(12) z(23) q(34) r(45) y(51)
    for p in P:
        if par(p,N): continue
        for q in P:
            for r in P:
                if par(q,N) and par(r,N): continue
                for y in Q:
                    z=3*N-p-q-r-y
                    if z<y or z>=N or z<=0: continue       # wlog y<=z
                    if pure(z,N): continue
                    cnt[0]+=1
                    ang=(p,z,q,r,y)
                    b=balanced(ang,N)
                    if not b or not b[0]: continue
                    cnt[1]+=1
                    if par(q,N)==0 and par(r,N)==0: row=[0,0,1,-1,1]
                    elif par(r,N)==1: row=[0,0,1,-1,-1]
                    else: row=[0,0,1,1,-1]
                    ok=lengths(ang,N,[[1,-1,0,0,0],row],0,0)
                    res.append(('I',ang,ok,b[1]))
                    if ok: cnt[2]+=1
    # shape II: A={1,3}; corners a(12) b(23) c(34) r(45) d(51); a+b odd pure, b+c pure, not all signs of 2,4,5 equal
    for a in Q:
        for b in Q:
            if (a+b)%1: continue
            if not pure(a+b,N) or par(a+b,N)==0: continue
            for c in Q:
                if not pure(b+c,N): continue
                for r in P:
                    d=3*N-a-b-c-r
                    if d<=0 or d>=N or pure(d,N): continue
                    s4 = 1 if par(b+c,N)==0 else -1        # sign of side 4 relative to side 2
                    s5 = s4*(1 if par(r,N) else -1)
                    if s4==1 and s5==1: continue
                    cnt[0]+=1
                    ang=(a,b,c,r,d)
                    bb=balanced(ang,N)
                    if not bb or not bb[0]: continue
                    cnt[1]+=1
                    row=[0,1,0,s4,s5]
                    ok=lengths(ang,N,[[1,0,-1,0,0],row],0,0)
                    res.append(('II',ang,ok,bb[1]))
                    if ok: cnt[2]+=1
    return cnt,res

def neighbours_ok(ang,N,c):
    # if every corner type is a single corner x, then both neighbours of x must occur at a half vertex or a corner of the rectangle
    h=types(ang,N)
    low=set(i for t in c+h for i in range(5) if t[i])
    singles=[t for t in c if sum(t)==1]
    if len(singles)<len(c): return True
    for t in singles:
        x=t.index(1)
        if (x-1)%5 in low and (x+1)%5 in low: return True
    return False

if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for N in range(a,b+1,2):
        cnt,res=run(N)
        surv=[x for x in res if x[2]]
        s2=[x for x in surv if neighbours_ok(x[1],N,x[3])]
        print(N,'pentagons',cnt[0],'balanced',cnt[1],'with positive sides',cnt[2],'and neighbours low',len(s2),flush=True)
        for x in s2[:5]: print('    SURVIVOR',x[0],x[1],[str(Fr(v,N)) for v in x[1]])
