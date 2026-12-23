# Curated by Paata Ivanisvili
# Room of constructor_A_part5.md, Section 5.1: longest passages, the sets W_eps and their shared sites (d = 5).
import itertools, sys
sys.setrecursionlimit(10000)
R=[(a,k) for a in (0,1) for k in (1,2)]+[(a,k) for a in range(-1,3) for k in range(3,7)]
S=set(R)
def nb2(z): return [(z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1)]
cnt={}
def rec(z,used,n):
    if z==(1,1): cnt[n]=cnt.get(n,0)+1
    for v in nb2(z):
        if v in S and v not in used:
            used.add(v); rec(v,used,n+1); used.discard(v)
rec((0,1),{(0,1)},1)
print('sites',len(R),'longest passages',max(cnt),cnt[max(cnt)])
d=5
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def unit(i,s=1): return tuple(s if j==i else 0 for j in range(d))
def W(i,s):
    U={tuple((a if j==0 else (s*k if j==i else 0)) for j in range(d)) for a,k in R}
    N=set(U)
    for q in U:
        for j in range(d):
            for t in (1,-1): N.add(add(q,unit(j,t)))
    return U,N-{unit(0,0),unit(0,1)}
Ws={i:W(i,1)[1] for i in range(1,d)}
ok=True
for i in Ws:
    assert all(1<=x[i]<=7 for x in Ws[i]); assert max(sum(map(abs,x)) for x in Ws[i])<=9; assert len(Ws[i])<=20*(2*d+1)
for i,j in itertools.combinations(Ws,2):
    sh=Ws[i]&Ws[j]
    ex={add(add(unit(0,a),unit(i)),unit(j)) for a in (0,1)}
    ok&= (sh==ex)
for i,j,k in itertools.combinations(Ws,3): ok&= not (Ws[i]&Ws[j]&Ws[k])
print('shared sites as stated',ok,'|W|',len(Ws[1]))
