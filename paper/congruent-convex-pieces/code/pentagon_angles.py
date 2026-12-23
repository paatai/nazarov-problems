# Curated by Paata Ivanisvili
"""Proposition 4.2 of the paper: angles of the pentagons that can occur (every n).  Exact rational arithmetic; unit of angle = 60 degrees.

Step 1.  More than n inner vertices have exactly three corners.  So the three-corner types T (multisets {i,j,k} of labels with
a_i+a_j+a_k = 6) have fractional packing number > 1: there are z_T >= 0 with sum z_T > 1 and sum z_T m_T <= (1,1,1,1,1).
An optimal basic solution uses linearly independent types; five independent types would give all angles 120 (sum 600, not 540);
so at most four types are needed.  We list all such families up to renaming, with the solution space of the angles
(0 < a_j < 3, sum a_j = 9, min a_j <= 1).
Step 2.  Families that do not force the angles 60 and 120 have one parameter t.  All corner relations (sum = 1) with at most RMAX
corners are solved for t, and for every such t we look for a certificate w (rational vector) with w.m >= 0 for all half and full
vertex types, w.m >= 1 for all corner types and sum w_j <= 0; it shows that the angles cannot be balanced.
RMAX = 40 is enough: at most 24 pieces meet at a corner of the triangle (Step 2 of the proof of Proposition 4.2; the table of the ends
of the parameter intervals that is used there is printed and checked here).
"""
import itertools, sys
from fractions import Fraction as F
from scipy.optimize import linprog
import numpy as np
k=5; RMAX=40
types=list(itertools.combinations_with_replacement(range(k),3))
vec={t:tuple(t.count(j) for j in range(k)) for t in types}
def solve(rows,nv):
    M=[[F(x) for x in r] for r in rows]; piv=[]; r=0
    for c in range(nv):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                q=M[i][c]; M[i]=[x-q*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    if any(all(x==0 for x in R[:nv]) and R[nv]!=0 for R in M): return None
    return M[:r],piv
def packing(T):
    """exact maximum of sum z over z>=0, sum z_t m_t <= 1, by enumeration of basic solutions (independent columns)"""
    q=len(T); cons=[[F(vec[t][j]) for t in T]+[F(1)] for j in range(k)]+[[F(-int(i==j)) for i in range(q)]+[F(0)] for j in range(q)]
    best=F(0)
    for S in itertools.combinations(cons,q):
        s=solve(S,q)
        if s is None or len(s[1])<q: continue
        z=[R[q] for R in s[0]]
        if all(sum(a*b for a,b in zip(c[:q],z))<=c[q] for c in cons): best=max(best,sum(z))
    return best
def interval(sol):
    """angles as affine functions of one parameter t (or constants); returns list (A_j,B_j) and the open interval of t"""
    M,piv=sol; free=[c for c in range(k) if c not in piv]
    return free
def canon(T):
    return min(tuple(sorted(tuple(sorted(p[x] for x in t)) for t in T)) for p in itertools.permutations(range(k)))
fams=[]; perms=list(itertools.permutations(range(k)))
def contains(T,U):   # does T contain a renamed copy of U ?
    TT=set(T)
    return any(all(tuple(sorted(p[x] for x in t)) in TT for t in U) for p in perms)
def strictbox(sol):
    """is there a solution with 0<a<3 and min<=1 ?  dimension 0,1 exactly; dimension 2 is only used for the first family"""
    M,piv=sol; free=[c for c in range(k) if c not in piv]; d=len(free)
    if d==0:
        a=[None]*k
        for R,c in zip(M,piv): a[c]=R[k]
        return ('point',a) if all(0<x<3 for x in a) and min(a)<=1 else None
    if d==1:
        f=free[0]; A=[F(0)]*k; B=[F(0)]*k; A[f]=F(0); B[f]=F(1)
        for R,c in zip(M,piv): A[c]=R[k]; B[c]=-R[f]
        lo,hi=F(-100),F(100)
        for a,b in zip(A,B):
            for c0,c1 in ((a,b),(3-a,-b)):        # c0 + c1 t > 0
                if c1>0: lo=max(lo,-c0/c1)
                elif c1<0: hi=min(hi,-c0/c1)
                elif c0<=0: return None
        if lo>=hi: return None
        # min <= 1 somewhere in the open interval
        ok=False
        for a,b in zip(A,B):
            if a+b*lo<1 or a+b*hi<1 or (b==0 and a<=1): ok=True
        return ('line',A,B,lo,hi) if ok else None
    for R,c in zip(M,piv):              # a coordinate that is constant must lie in (0,3)
        if all(R[j]==0 for j in range(k) if j!=c) and not 0<R[k]<3: return None
    return ('plane',M,piv)
print('Step 1: families of three-corner types')
lines=[]
for size in range(1,5):
    seen=set()
    for T in itertools.combinations(types,size):
        if any(all(j in t for t in T) for j in range(k)): continue
        sol=solve([list(vec[t])+[6] for t in T]+[[1]*k+[9]],k)
        if sol is None or len(sol[1])<size+1: 
            if sol is None: continue
        box=strictbox(sol)
        if box is None: continue
        c=canon(T)
        if c in seen: continue
        seen.add(c)
        if any(contains(T,U) for U in fams): continue
        if packing(T)<=1: continue
        fams.append(T)
        if box[0]=='plane':
            M,piv=box[1],box[2]; print('  ',T,'packing',packing(T),'two parameters:',[[str(x) for x in R] for R in M])
            assert any(R[:k].count(0)==4 and R[k]==1 for R in M) and any(R[:k].count(0)==4 and R[k]==2 for R in M)
        elif box[0]=='point': print('  ',T,'packing',packing(T),'angles',[str(60*x) for x in box[1]]); assert 1 in box[1] and 2 in box[1]
        else:
            _,A,B,lo,hi=box
            s=['%s%+gt'%(a,float(b)) if b!=0 else str(a) for a,b in zip(A,B)]
            forced=any(a==1 and b==0 for a,b in zip(A,B)) and any(a==2 and b==0 for a,b in zip(A,B))
            print('  ',T,'packing',packing(T),'angles',s,'t in (%s,%s)'%(lo,hi),'(60 and 120 occur)' if forced else '')
            if not forced: lines.append((A,B,lo,hi))
print('Ends of the parameter intervals at which angles tend to 0 (s = smallest vanishing angle, others A+B s):')
table=set()
for A,B,lo,hi in lines:
    for t0,sg in ((lo,1),(hi,-1)):                       # t = t0 + sg*u, u > 0 small
        val=[a+b*t0 for a,b in zip(A,B)]; slope=[sg*b for b in B]; van=[j for j in range(k) if val[j]==0]
        assert all(0<=v<=3 for v in val)
        if not van: assert min(val)>=F(1,24); continue
        m=min(slope[j] for j in van); assert m>0
        row=tuple(sorted((val[j],slope[j]/m) for j in range(k))); table.add(row)
        assert all((v==0 and b>=1) or (v>=F(3,2) and (4*v).denominator==1 and abs(b)<=F(3,2)) for v,b in row) and sum(b for v,b in row)==0
for row in sorted(table): print('   ',['%s%+gs'%(v,float(b)) for v,b in row])
def reps(al,target):
    out=[]
    def rec(j,rem,m):
        if j==k-1:
            q=rem/al[j]
            if q.denominator==1: out.append(tuple(m+[int(q)]))
            return
        c=0
        while c*al[j]<=rem: rec(j+1,rem-c*al[j],m+[c]); c+=1
    rec(0,F(target),[]); return out
def certificate(al):
    C,H,U=reps(al,1),reps(al,3),reps(al,6)
    A=[[-x for x in m] for m in C]+[[-x for x in m] for m in H+U]+[[1]*k]; b=[-1]*len(C)+[0]*len(H+U)+[0]
    r=linprog([1.0]*k+[1.0]*k,A_ub=np.array([a+[-x for x in a] for a in A],float),b_ub=b,bounds=[(0,None)]*(2*k),method='highs')
    if r.status!=0: return None
    w=[F(r.x[j]-r.x[k+j]).limit_denominator(10000) for j in range(k)]
    if all(sum(a*b for a,b in zip(w,m))>=1 for m in C) and all(sum(a*b for a,b in zip(w,m))>=0 for m in H+U) and sum(w)<=0: return w
    raise SystemExit('certificate not exact for %s'%al)
# merge equal lines (same set of angles as functions, up to renaming and change of parameter)
print('Step 2: one-parameter families, distinct angle sets'); done={}; total=0; bal=[]
for A,B,lo,hi in lines:
    small=[j for j in range(k)]
    cands=set()
    # corner relations: at most two different labels (at most two angles are <= 60)
    for i in range(k):
        for r in range(1,RMAX+1):
            if B[i]!=0: cands.add((F(1,r)-A[i])/B[i])
            elif A[i]*r==1: raise SystemExit('constant corner')
        for j in range(i+1,k):
            for r in range(1,RMAX):
                for s in range(1,RMAX+1-r):
                    a,b=r*A[i]+s*A[j],r*B[i]+s*B[j]
                    if b!=0: cands.add((1-a)/b)
                    elif a==1: raise SystemExit('constant corner')
    for t in cands:
        if not lo<t<hi: continue
        al=tuple(sorted(a+b*t for a,b in zip(A,B)))
        if al in done: continue
        if al[0]>1: continue
        if not reps(al,1): continue
        total+=1; w=certificate(al); done[al]=w
        if w is None: bal.append(al)
print('  angle sets with a corner relation:',total,'; sets without certificate:')
for al in sorted(bal): print('     ',[str(60*x) for x in al],'(60 and 120 occur)' if 1 in al and 2 in al else 'SPORADIC')
