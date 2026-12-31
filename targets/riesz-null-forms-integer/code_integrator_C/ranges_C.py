# Curated by Paata Ivanisvili
"""Bookkeeping for the pairs that follow from the 17 forms (exact arithmetic with half-integers; all interval end points are integers, so s in (k,k+1) is represented by k+1/2).
Rules: P = positive for min(s,d-s)<=15 (Part 3); the seeds (m,d1(m)), (d1(m)-m,d1(m)); R1: (s,d') => (s,d), s<d<d'; R2: (s',d') => (s'-j,d), 1<=j<=d'-d, 1<s'-j<d; D: (S,d) => (d-S,d) if 2S-d>=1; for integers also D for every S (Lemma 4 and restriction).
Claims: integers: positive if d<=d1(m), m=min(n,d-n) (d<=64 for all); non-integers: positive if d<=62 or M<=15 or d<=d1(M)-2, M=ceil(min(s,d-s)).  Checked: the rules give exactly the claimed set (nothing less, nothing more) for d<=320."""
from fractions import Fraction as F
import math
d1=dict(zip(range(16,33),(300,180,124,104,90,82,77,73,70,68,66,65,65,64,64,64,64)))
seeds=[(F(m),d) for m,d in d1.items()]+[(F(d-m),d) for m,d in d1.items()]
def base(s,d): return min(s,d-s)<=15
def by_rules(s,d):
    if base(s,d): return True
    def direct(s):      # seeds with R1, R2
        for S,D in seeds:
            if S==s and s<d<=D: return True
            j=S-s
            if j>=1 and j<=D-d: return True
        return False
    if direct(s): return True
    S=d-s
    if s.denominator==1:            # integers: kernels of the seeds (m,d1) are regular, Lemma 4 in every dimension d<=d1(m)
        m=min(s,S); return int(m) in d1 and d<=d1[int(m)]
    return 2*S-d>=1 and direct(S)
bad=0; n=0; first=[]
for d in range(17,321):
    for q in range(3,2*d-1):
        s=F(q,2)
        if not 1<s<d: continue
        k=min(s,d-s)
        if s.denominator==1: claim= k<=15 or (int(k) in d1 and d<=d1[int(k)])
        else: M=math.ceil(k); claim= k<=15 or d<=62 or (M in d1 and d<=d1[M]-2)
        r=by_rules(s,d); n+=1
        if r!=claim: bad+=1; print('DIFFERENCE',s,d,r,claim)
        if not claim and s.denominator==1 and d<=65: first.append((int(s),d))
print('pairs tested',n,'differences',bad); print('first open integer pairs',first)
print('non-integers: M -> largest d',{M:d1[M]-2 for M in d1 if d1[M]-2>62})
# what Theorem 2(iii) of the text gives alone for s<d-s
A={k:max(d for d in range(2*k+1,320) if any((k+F(1,2)<=m-1 and d-(k+F(1,2))<=D-m) for m,D in d1.items())) for k in range(15,28)}
print('text alone, s in (k,k+1), s<d-s: largest d',A)
