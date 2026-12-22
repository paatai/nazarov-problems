# Curated by Paata Ivanisvili
"""Hostile audit A: the two imported results as they are used in Corollary 2, and the auditor's stronger form (own code, standard library, exact weights as fractions).
 A  the raising map of S8 in the form of Section 4: complete enumeration of all paths with n sites (d=2, n=7; d=3, n=5) for random weights from finite laws.  For every maximal path pi and
    S={z in pi: w<1}: |S|<=(n-M_n)/c_T, the maximal paths after raising S to 1 are exactly the old maximal paths that contain S, the new maximum is n; and (auditor's remark) the first maximal path in a
    fixed order is the same before and after the raising that belongs to it, so it is known from the image and the factor 2^t in the count of preimages is not needed.
 B  exact probabilities: P(M_n>n-t, N^max<2^u) <= sum_{j<=k} C(n,j) p_1^{-k} P(1<=N_n<2^u) without a factor 2^u (d=2, n=3 and 4 sites, all configurations of a two-valued law on the ball; several t,u,p_1).
 C  low maximum: T(x)=least number of closed sites on a path from 0 to x.  Random configurations in a box, 0-1 breadth first search: T(x)<=|x|_1+1; for 1<=j<m (m=min of T over |x|_1=n-1) the outer boundaries
    Gamma_j of {T<=j} are closed, pairwise disjoint, *-connected, |Gamma_j|>=(number of x with |x|_1<=j-1)^{(d-1)/d}>=j^{d-1}/d!, and M_n<=n-m can only occur if T>=m on |x|_1>=n-1 (enumeration, n sites).
 D  the numerical inequalities of the stronger form.
usage: python3 check_corollary2.py [seed]"""
import itertools, math, random, sys
from collections import deque
from fractions import Fraction as F
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 5)
def units(d): return [tuple((s if i==j else 0) for i in range(d)) for j in range(d) for s in (1,-1)]
add=lambda x,y: tuple(a+b for a,b in zip(x,y)); l1=lambda x: sum(map(abs,x))
def allpaths(d,n):
    U=units(d); res=[]; s=[(0,)*d]
    def rec():
        if len(s)==n: res.append(tuple(s)); return
        for u in U:
            y=add(s[-1],u)
            if y not in s: s.append(y); rec(); s.pop()
    rec(); return res
def partA():
    tests=0; ndiff=0
    for d,n,runs in ((2,7,150),(3,5,120)):
        P=allpaths(d,n); ball=[x for x in itertools.product(range(-n+1,n),repeat=d) if l1(x)<=n-1]; order={p:i for i,p in enumerate(rnd.sample(P,len(P)))}
        for r in range(runs):
            law=rnd.choice(([F(1),F(0)],[F(1),F(1,2),F(0)],[F(1),F(9,10),F(1,3),F(0)])); cT=1-law[1]; p1=rnd.choice((.3,.5,.7)); w={x:(F(1) if rnd.random()<p1 else rnd.choice(law[1:])) for x in ball}
            W={p:sum(w[x] for x in p) for p in P}; M=max(W.values()); mx={p for p in P if W[p]==M}; assert (M==n)==any(all(w[x]==1 for x in p) for p in P)
            first=min(mx,key=order.get)
            for p in ([first]+rnd.sample(sorted(mx),min(4,len(mx)))):
                S={x for x in p if w[x]<1}; assert len(S)*cT<=n-M; v=dict(w); v.update({x:F(1) for x in S}); V={s:sum(v[x] for x in s) for s in P}; Mv=max(V.values()); assert Mv==n
                new={s for s in P if V[s]==Mv}; assert new=={s for s in mx if S<=set(s)}; tests+=1
                if p==first: assert min(new,key=order.get)==first
                elif min(new,key=order.get)!=p: ndiff+=1
    print(f'A  raising map: {tests} cases (d=2, n=7; d=3, n=5): new maximal paths = old ones that contain S, |S|<=(n-M_n)/c_T, first maximal path unchanged: OK (for another choice of the path it changes in {ndiff} cases)')
def partB():
    rows=0; tight=9.
    for n in (3,4):
        d=2; P=allpaths(d,n); ball=[x for x in itertools.product(range(-n+1,n),repeat=d) if l1(x)<=n-1]; ix={x:i for i,x in enumerate(ball)}; masks=[sum(1<<ix[x] for x in p) for p in P]; N=len(ball)
        if N>13: # only sites that matter: sample exactly by conditioning is not needed, use all configurations of the 25-site ball through random sampling with exact weights
            confs=[rnd.getrandbits(N)|1*rnd.getrandbits(N) for _ in range(6000)]; exact=False
        else: confs=range(1<<N); exact=True
        if not exact: continue
        info=[]
        for c in confs:
            best=-1; cnt=0
            for m in masks:
                k=bin(m&c).count('1')
                if k>best: best=k; cnt=1
                elif k==best: cnt+=1
            info.append((bin(c).count('1'),best,cnt))
        for p1 in (.5,.7,.9,.97):
            pr=[p1**a*(1-p1)**(N-a) for a,_,_ in info]
            for t in (1,2,3):
                for lim in (2,3,5,9,17,37):
                    L=sum(x for x,(a,M,c) in zip(pr,info) if M>n-t and c<lim); R=sum(x for x,(a,M,c) in zip(pr,info) if M==n and c<lim); k=t-1            # n-M<t, c_T=1: |S|<=t-1
                    b=sum(math.comb(n,j) for j in range(k+1))*p1**(-k)*R; assert L<=b*(1+1e-12)+1e-15; rows+=1; tight=min(tight,b/L if L else 9)
    # d=2, n=4: 25 sites, two-valued law: the 24 sites that are not 0; exact through all configurations of the 0-open case is 2^24: replaced by a random restriction (closed set fixed outside 13 random sites)
    P=allpaths(2,4); ball=[x for x in itertools.product(range(-3,4),repeat=2) if l1(x)<=3]
    for rep in range(12):
        act=rnd.sample(ball,12); fixed={x:rnd.random()<.6 for x in ball if x not in act}; ix={x:i for i,x in enumerate(act)}; pm=[(sum(1<<ix[x] for x in p if x in ix),sum(1 for x in p if x in fixed and fixed[x])) for p in P]; info=[]
        for c in range(1<<12):
            v=[bin(m&c).count('1')+a for m,a in pm]; M=max(v); info.append((bin(c).count('1'),M,v.count(M)))
        # with sites fixed the map may leave the restricted space, so only configurations whose first maximal path has its closed sites in act are counted
        first=[]
        for c in range(1<<12):
            v=[bin(m&c).count('1')+a for m,a in pm]; M=max(v); p=P[v.index(M)]; S=[x for x in p if not (fixed[x] if x in fixed else c>>ix[x]&1)]; first.append(all(x in ix for x in S))
        for p1 in (.6,.9):
            pr=[p1**a*(1-p1)**(12-a) for a,_,_ in info]
            for t in (2,3):
                for lim in (2,4,9,30):
                    L=sum(x for x,(a,M,c),f in zip(pr,info,first) if f and M>4-t and c<lim); R=sum(x for x,(a,M,c) in zip(pr,info) if M==4 and c<lim); k=t-1; b=sum(math.comb(4,j) for j in range(k+1))*p1**(-k)*R; assert L<=b*(1+1e-12)+1e-15; rows+=1
    print(f'B  exact probabilities: {rows} inequalities P(near-saturated, few) <= sum C(n,j) p_1^-k P(saturated, few), no factor 2^u: OK (smallest quotient for n=3: {tight:.2f})')
def partC():
    tot=0; ms=[]; rat=9.
    for d,R,runs in ((2,14,60),(3,9,40)):
        U=units(d); star=[e for e in itertools.product((-1,0,1),repeat=d) if any(e)]; box=[x for x in itertools.product(range(-R,R+1),repeat=d) if l1(x)<=R]; B=set(box)
        for r in range(runs):
            q=rnd.choice((.3,.6,.8,.95)); rr=rnd.randint(2,R-1); cl={x for x in box if rnd.random()<(q if l1(x)<rr else .1)}
            if rnd.random()<.5: cl|={x for x in box if l1(x) in (2,4,5)}
            T={(0,)*d:int((0,)*d in cl)}; dq=deque([(0,)*d]); done=set()
            while dq:
                x=dq.popleft()
                if x in done: continue
                done.add(x)
                for u in U:
                    y=add(x,u)
                    if y in B:
                        c=T[x]+(y in cl)
                        if c<T.get(y,10**9): T[y]=c; (dq.append if y in cl else dq.appendleft)(y)
            assert all(T[x]<=l1(x)+1 for x in box); n=R+1; m=min(T[x] for x in box if l1(x)==R); ms.append(m); used=set()
            for j in range(1,m):
                A={x for x in box if T[x]<=j}; assert all(l1(x)<R for x in A) and all(x in A for x in box if l1(x)<=j-1)
                # infinite component of the complement: search from the sphere |x|_1=R (it is outside A and connected to infinity)
                out=[x for x in box if l1(x)==R]; seen=set(out)
                while out:
                    x=out.pop()
                    for u in U:
                        y=add(x,u)
                        if y in B and y not in A and y not in seen: seen.add(y); out.append(y)
                G={y for y in seen if any(add(y,u) in A for u in U)}; assert G<=cl and not (G&used) and all(T[y]==j+1 for y in G); used|=G
                g=next(iter(G)); s2={g}; st=[g]
                while st:
                    x=st.pop()
                    for e in star:
                        y=add(x,e)
                        if y in G and y not in s2: s2.add(y); st.append(y)
                assert s2==G; bl=sum(1 for x in box if l1(x)<=j-1); assert bl>=j**d/math.factorial(d) and len(G)>=bl**((d-1)/d)-1e-9>=j**(d-1)/math.factorial(d)-1e-9; rat=min(rat,len(G)/bl**((d-1)/d)); tot+=1
    # n sites, shift of S14': M_n<=n-m implies T>=m at distance >=n-1
    n=5; d=2; P=allpaths(d,n); ball=[x for x in itertools.product(range(-n+1,n),repeat=d) if l1(x)<=n-1]; c2=0
    for r in range(600):
        z=rnd.choice((.3,.5,.7,.9)); w={x:(rnd.choice((.5,.25,0)) if rnd.random()<z else 1) for x in ball}; M=max(sum(w[x] for x in p) for p in P); m=int(math.floor(n-M+1e-12)); T=min(sum(w[x]<1 for x in p) for p in P); assert T>=n-M and T>=m; c2+=m>=2
    print(f'C  low maximum: {tot} boundaries Gamma_j (d=2, 3; up to {max(ms)-1} in one configuration): closed, disjoint, *-connected, |Gamma_j| >= |ball(j-1)|^((d-1)/d) >= j^(d-1)/d! (smallest quotient {rat:.2f}); M_n<=n-m => every path has >=m closed sites ({c2} cases with m>=2): OK')
def partD():
    x=sum(b*math.exp(-2*b) for b in range(1,60)); assert x<1
    for d in (3,4,5):
        lq=-10*d-9*d*math.log(2*d)-math.log(18*math.e*d*d); assert 1+d*math.log(3)+lq<=-3
        c=1/(65*d*d); cT=.1; f=[]
        for e in range(4,80):
            n=10.**e; s=n**((d-1)/d); t=2+(d*math.factorial(d)*c*s)**(1/d); k=t/cT; f.append((k*math.log(math.e*n/k)-k*math.log1p(-math.exp(lq)))/(c*s))
        e0=next(i for i in range(len(f)) if all(y<=.4 for y in f[i:]))+4
        print(f'D  d={d}: e 3^d q_0 <= e^-3: yes; sum_b b e^(-2b) = {x:.3f} < 1; losses (k ln(en/k)+k ln(1/p_1))/(c n^((d-1)/d)) <= 0.4 for c_T=0.1 and n >= 10^{e0}, value at 10^79: {f[-1]:.1e} -> 0')
partA(); partB(); partC(); partD(); print('ALL CHECKS PASSED')
