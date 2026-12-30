# Curated by Paata Ivanisvili
# Random B_3-sets A and sets B with bounded R(B) and many popular differences a-b.
import numpy as np, itertools, collections
rng=np.random.default_rng(1)
def is_Bh(A,h):
    s=set()
    for c in itertools.combinations_with_replacement(sorted(A),h):
        t=sum(c)
        if t in s: return False
        s.add(t)
    return True
def R_of(B):
    c=collections.Counter(a-b for a in B for b in B if a!=b); return max(c.values()) if c else 0
def greedy_B3(n,top):                                     # stops after 400 failures in a row, so the set may be smaller than n
    A=[]; miss=0
    while len(A)<n and miss<400:
        x=int(rng.integers(-top,top))
        if x not in A and is_Bh(A+[x],3): A.append(x); miss=0
        else: miss+=1
    return sorted(A)
def make_B(A,shifts,keep,Rmax,extra,top):
    # B from translates of A (popular differences k = shifts) and random points, thinned until R(B)<=Rmax
    B=[a-k for k in shifts for a in A if rng.random()<keep]+[int(x) for x in rng.integers(-top,top,extra)]
    B=[b for b in dict.fromkeys(B) if b not in set(A)]; rng.shuffle(B); C=[]
    cnt=collections.Counter()
    for b in B:
        d=[x for c in C for x in (b-c,c-b)]; dc=collections.Counter(d)
        if all(cnt[x]+dc[x]<=Rmax for x in dc): C.append(b); cnt.update(d)
    return sorted(C)
