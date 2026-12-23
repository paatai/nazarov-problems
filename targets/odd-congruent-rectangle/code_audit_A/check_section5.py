# Curated by Paata Ivanisvili
# Independent check of Section 5 (sides of A not adjacent), evidence only.
# All angles are multiples of 1/N.  a=1/2 fills a corner of the rectangle; b and d (its neighbours) occur at a half vertex or at a
# corner of the rectangle.  By Lemma 3.1 only these vertices occur: one mixed corner (sum 1/2), two mixed corners (sum 1),
# four mixed corners (sum 2), and {r, two mixed corners} (sum 2).  Linear programming (scale invariant): all corners equally often.
# Expected from the proof: the only feasible tuples have b=d=1/2 (these are excluded by the geometry of the pentagon).
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
import numpy as np
from scipy.optimize import linprog
def pure(x,N): return F(x,N).denominator%2==1
feas=0; tup=0; odd=[]
for N in range(int(sys.argv[1]),int(sys.argv[2])+1,2):
    P=[x for x in range(1,N) if pure(x,N)]; Q=[x for x in range(1,N) if not pure(x,N)]
    a=N//2
    if pure(a,N): continue
    for r in P:
        for b in Q:
            for c in Q:
                d=3*N-a-b-c-r
                if d<=0 or d>=N or pure(d,N): continue
                tup+=1
                m=(a,b,c,d); T=[]; tag=[]
                for i in range(4):
                    if 2*m[i]==N: T.append([int(j==i) for j in range(4)]+[0]); tag.append(('c',i))
                for i,j in cwr(range(4),2):
                    if m[i]+m[j]==N:
                        v=[0]*5; v[i]+=1; v[j]+=1; T.append(v); tag.append(('h',i,j))
                    if m[i]+m[j]+r==2*N:
                        v=[0]*5; v[i]+=1; v[j]+=1; v[4]=1; T.append(v); tag.append(('t',i,j))
                for q in cwr(range(4),4):
                    if sum(m[i] for i in q)==2*N:
                        v=[0]*5
                        for i in q: v[i]+=1
                        T.append(v); tag.append(('f',)+q)
                k=len(T); A=np.array(T,float).T
                Aeq=np.hstack([A,-np.ones((5,1))]); 
                Aub=[]; bub=[]
                row=[-1.0 if t==('c',0) else 0.0 for t in tag]+[0]; Aub.append(row); bub.append(-1)
                for w in (1,3): Aub.append([-1.0 if t[0] in 'ch' and w in t[1:] else 0.0 for t in tag]+[0]); bub.append(-1)
                s=linprog(np.zeros(k+1),A_ub=np.array(Aub),b_ub=bub,A_eq=Aeq,b_eq=np.zeros(5),bounds=[(0,None)]*(k+1),method='highs')
                if s.status==0:
                    feas+=1
                    if not (2*b==N and 2*d==N): odd.append((N,[str(F(x,N)) for x in (a,b,c,r,d)]))
print('tuples',tup,'feasible',feas,'feasible with (b,d) != (1/2,1/2):',len(odd),odd[:5])
