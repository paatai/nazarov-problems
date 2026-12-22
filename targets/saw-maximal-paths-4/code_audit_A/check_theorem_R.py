# Curated by Paata Ivanisvili
"""Second reading of Theorem R in blind_reconstruction_A.md (own code, standard library).
 1  key step: O = {sites of top value} u {other sites of ONE maximal path}; every path with n sites from 0 in O is maximal (complete enumeration, d=2, n=7 and d=3, n=5, laws with 2, 3 and 4 values).
 2  Lemmas 1 and 2: random paths without shortcuts (d=2,3,4), random allowed sets O: a move (D) or (F) exists at every index 1<i<n; chosen indices without conflicts; the 2^k cut paths are different paths with n sites in O.
 3  numbers: q_0 = (2d 4^d e)^{-16d} satisfies the condition of Lemma 3(b); k_n >= n/(50d) from which n on."""
import itertools, math, random
rnd=random.Random(11)
def units(d): return [tuple((s if i==j else 0) for i in range(d)) for j in range(d) for s in (1,-1)]
add=lambda x,y: tuple(a+b for a,b in zip(x,y)); sub=lambda x,y: tuple(a-b for a,b in zip(x,y)); dot=lambda x,y: sum(a*b for a,b in zip(x,y))
def allp(d,n):
    U=units(d); s=[(0,)*d]; r=[]
    def rec():
        if len(s)==n: r.append(tuple(s)); return
        for u in U:
            y=add(s[-1],u)
            if y not in s: s.append(y); rec(); s.pop()
    rec(); return r
c=0; big=0
for d,n,runs in ((2,7,250),(3,5,200)):
    P=allp(d,n); S=sorted({x for p in P for x in p})
    for _ in range(runs):
        law=rnd.choice(((6,0),(6,3,0),(6,5,2,0))); p=rnd.choice((.2,.4,.6,.8)); w={x:(6 if rnd.random()<p else rnd.choice(law[1:])) for x in S}; W=[sum(w[x] for x in q) for q in P]; M=max(W); mx=[q for q,v in zip(P,W) if v==M]
        for q in rnd.sample(mx,min(3,len(mx))):
            O={x for x in S if w[x]==6}|set(q); inn=[v for r,v in zip(P,W) if all(x in O for x in r)]; assert inn and all(v==M for v in inn); c+=1; big+=len(inn)>1
print(f'1  key step: {c} maximal paths, all paths in O are maximal (more than one path in O in {big} cases): OK')
def rp(d,n):
    U=units(d)
    while True:
        s=[(0,)*d]; Z={s[0]}
        for _ in range(60*n):
            if len(s)==n: return s
            k=[y for y in (add(s[-1],u) for u in U) if y not in Z and sum(add(y,v) in Z for v in U)==1]
            if k: y=rnd.choice(k); s.append(y); Z.add(y)
            else:
                for _ in range(min(len(s)-1,rnd.randint(1,8))): Z.discard(s.pop())
tot=0; F=0
for d,runs in ((2,150),(3,150),(4,60)):
    U=units(d); n=60
    for _ in range(runs):
        s=rp(d,n); Z=set(s); ds={add(x,u) for x in s for u in U}-Z; O=Z|{y for y in ds if rnd.random()<.9}; mv={}
        for i in range(2,n):                                              # 1<i<n, s_i=s[i-1]
            a,b=s[i-1],s[i]; v=sub(b,a); D=[(add(a,e),add(b,e)) for e in U if dot(e,v)==0 and add(a,e) not in Z and add(b,e) not in Z]; y=sub(add(s[i-2],b),a); f=[(y,)] if dot(sub(a,s[i-2]),v)==0 and y not in Z else []
            assert D or f; assert D or d==2; m=rnd.choice(D or f); F+=len(m)==1
            if i<=n//2: mv[i]=m
        J=[]; used=set()
        for i in rnd.sample(sorted(mv),len(mv)):
            if all(y in O for y in mv[i]) and not any(abs(i-j)==1 for j in J) and not used&set(mv[i]): J.append(i); used|=set(mv[i])
        J=sorted(rnd.sample(J,min(6,len(J)))); res=set()
        for B in itertools.product((0,1),repeat=len(J)):
            on={i for i,b in zip(J,B) if b}; t=[]
            for i in range(1,n+1):
                if i in on and len(mv[i])==1: t.append(mv[i][0])
                else: t.append(s[i-1])
                if i in on and len(mv[i])==2: t+=list(mv[i])
            assert len(set(t))==len(t)>=n; t=t[:n]; assert all(x in O for x in t) and all(sum(map(abs,sub(x,y)))==1 for x,y in zip(t,t[1:])) and t[0]==(0,)*d; res.add(tuple(t))
        assert len(res)==2**len(J); tot+=len(res)
print(f'2  moves: {tot} cut paths from paths without shortcuts (d=2,3,4), all different and in O; moves of type (F) used {F} times: OK')
for d in (2,3,4,5):
    lq=-16*d*math.log(2*d*4**d*math.e); assert lq+math.log(2)+d*math.log(9)<=-1-math.log(2); n0=next(n for n in range(1,10**6) if all(k//(40*d+15)>=k/(50*d) for k in range(n,n+20000)))
    print(f'3  d={d}: log10 q_0 = {lq/math.log(10):.1f}, condition of Lemma 3(b) holds; k_n >= n/(50d) for n >= {n0}')
print('ALL CHECKS PASSED')
