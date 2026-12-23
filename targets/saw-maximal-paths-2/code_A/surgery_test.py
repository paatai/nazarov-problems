# Curated by Paata Ivanisvili
# Brute-force test of Lemma 4.1 (exact surgery) of constructor_A_part4.md in 6 x 5 boxes; 150 random places, no failure (12:32 PT, 22 December 2026).
import random, itertools, sys
sys.setrecursionlimit(10000)
W,H=6,5
def nb(z):
    x,y=z
    for a,b in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0<=a<W and 0<=b<H: yield (a,b)
def paths(a,b,allowed):
    if a not in allowed or b not in allowed: return
    P=[a]; used={a}
    def rec():
        if P[-1]==b: yield tuple(P); return
        for v in nb(P[-1]):
            if v in allowed and v not in used:
                P.append(v); used.add(v)
                yield from rec()
                P.pop(); used.discard(v)
    yield from rec()
def fillings(L,opn):
    ends={z for pr in L for z in pr}
    def rec(k,free):
        if k==len(L): yield (); return
        a,b=L[k]
        rest={z for pr in L[k+1:] for z in pr}
        for p in paths(a,b,(free-rest)|{a,b}):
            for q in rec(k+1,free-set(p)): yield (p,)+q
    yield from rec(0,set(opn))
def longest(L,opn):
    best=-1; res=[]
    for f in fillings(L,opn):
        s=sum(map(len,f))
        if s>best: best=s; res=[f]
        elif s==best: res.append(f)
    return best,res
rng=random.Random(5); cases=0; fail=0; tries=0
while cases<150 and tries<200000:
    tries+=1
    opn={(x,y) for x in range(W) for y in range(H) if rng.random()<0.5}
    if len(opn)<8: continue
    L=[]; zs=list(opn); rng.shuffle(zs)
    for k in range(rng.choice([1,2])): L.append((zs[2*k],zs[2*k+1]))
    best,res=longest(L,opn)
    if len(res)!=1 or best<4: continue
    r=res[0]; V={z for p in r for z in p}
    for att in range(30):
        tau=rng.choice(r)
        if len(tau)<2: continue
        i=rng.randrange(len(tau)-1); j=rng.randrange(i+1,min(len(tau),i+4))
        seg=set(tau[i+1:j]); oth=[(x,y) for x in range(W) for y in range(H) if (x,y) not in V]
        okU=[z for z in oth if not any(v in V and v not in seg and v not in (tau[i],tau[j]) for v in nb(z))]
        if len(okU)<4: continue
        U={z for z in okU if rng.random()<0.85}
        ps=list(paths(tau[i],tau[j],U|{tau[i],tau[j]}))
        ps=[p for p in ps if len(p)>2]
        if not ps: continue
        m=max(map(len,ps)); lp=[p for p in ps if len(p)==m]
        if m-2<j-i or len(lp)<2: continue
        new=set(opn)|U
        for z in U:
            for v in nb(z):
                if v not in U and v not in (tau[i],tau[j]): new.discard(v)
        new-=seg
        b2,res2=longest(L,new)
        pred=set()
        for p in lp:
            t2=tau[:i]+p+tau[j+1:]
            pred.add(tuple(t2 if q is tau else q for q in r))
        cases+=1
        if set(res2)!=pred: fail+=1
        break
print('places tested',cases,'failures',fail,'configurations tried',tries)
