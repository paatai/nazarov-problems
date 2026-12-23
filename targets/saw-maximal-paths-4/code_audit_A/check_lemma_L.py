# Curated by Paata Ivanisvili
"""Second reading of Lemma L in check_section6.md, Part 3 (own code, standard library): the two geometric steps.
 1  Step (2): projections of the wedge G = 2kF+B(k) to the first two coordinates; random lattice paths from 0 in G, from t in the images for the directions (-1,1) and (1,-1), stopped at the square [-k,s]^2: end positions as in
    the text, x_1+x_2 >= 3s/4-O(k) on the second pair, and the two projections always have a common lattice point, for s >= s_0(k).  Also biased paths along the borders of the wedges.
 2  Step (3): the route from v to w in Q=[-m,m]^2 x J_3 x...: all boxes Q_s used are contained in Q, the route ends in w, the number of moves is bounded (d=3,4,5; v, w also at corners), for m >= m_0(k).
 3  Step (1): F is connected; a set of closed sites that cuts the wedge at distance t has at least ct sites (width of F at distance t)."""
import itertools, random
rnd=random.Random(4)
inF=lambda a,b: a>=0 and b>=0 and a/2-1<=b<=2*a+1
def inG(k):
    c={}
    def f(x,y):
        if (x,y) not in c: c[x,y]=any(inF(a,b) for a in range((x-k)//(2*k),(x+k)//(2*k)+1) for b in range((y-k)//(2*k),(y+k)//(2*k)+1) if abs(x-2*k*a)<=k and abs(y-2*k*b)<=k)
        return c[x,y]
    return f
def walk(G,o,sx,sy,k,s,mode):
    """random lattice path from o in o+(sx,sy)-image of G, stopped at the first site on the border of [-k,s]^2 that it leaves through; mode: preferred slope"""
    x,y=o; p=[(x,y)]
    while True:
        opt=[]
        for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
            u,v=(x+dx-o[0])*sx,(y+dy-o[1])*sy
            if G(u,v): opt.append((dx,dy))
        out=[(a,b) for a,b in opt if not (-k<=x+a<=s and -k<=y+b<=s)]
        if out: return p
        w=[]
        for a,b in opt: w.append({0:1,1:6 if a else 1,2:6 if b else 1}[mode]*(4 if a*sx+b*sy>0 else 1))
        a,b=rnd.choices(opt,w)[0]; x+=a; y+=b; p.append((x,y))
def part1():
    for k in (1,2,3):
        G=inG(k); n=0; mn=9e9
        for s in (40*k,41*k+1,60*k,100*k):
            t=(s//2,s//2)
            for _ in range(60):
                a=walk(G,(0,0),1,1,k,s,rnd.randint(0,2)); b=walk(G,t,-1,1,k,s,rnd.randint(0,2)); c=walk(G,t,1,-1,k,s,rnd.randint(0,2)); e=a[-1]; f=b[-1]; g=c[-1]; C=12*k
                assert (e[1]==s and e[0]>=s/2-C) or (e[0]==s and e[1]>=s/2-C); assert (f[0]==-k and f[1]>=3*s/4-C) or (f[1]==s and f[0]<=s/4+C); assert (g[1]==-k and g[0]>=3*s/4-C) or (g[0]==s and g[1]<=s/4+C)
                mn=min(mn,min(x+y for x,y in b+c)-3*s/4); assert min(x+y for x,y in b+c)>=3*s/4-C and set(a)&(set(b)|set(c)); n+=1
        print(f'1  k={k}: {n} triples of paths, s >= {40*k}: end positions as stated with O(k)=12k, min(x1+x2)-3s/4 = {mn:.1f}, always a common lattice point: OK')
def part2():
    for d in (3,4,5):
        for k in (1,2,3):
            R=4*k+3; big=0
            for m in (45*k+R,60*k+R,200*k+R):
                for _ in range(300):
                    J=[(a,a+R-1) for a in (rnd.randint(-5,5) for _ in range(d-2))]; pick=lambda: [rnd.choice((-m,m,rnd.randint(-m,m))) for _ in range(2)]+[rnd.choice((l,h,rnd.randint(l,h))) for l,h in J]; v,w=pick(),pick(); mid=[(l+h)//2 for l,h in J]; cnt=[0]
                    def straight(x):
                        y=[max(-(m-k),min(m-k,c)) for c in x[:2]]+mid; st=sum(abs(a-b) for a,b in zip(x,y)); assert st<=d*R; cnt[0]+=st; return y
                    def diag(x,s,e):                                      # move by e*floor(s/2) in the first two coordinates; the box is [-k,s+k] in the direction e, [-k,k] in the others
                        for c,q in zip(x[:2],e): lo,hi=sorted((c-q*k,c+q*(s+k))); assert -m<=lo and hi<=m
                        for c,(l,h) in zip(x[2:],J): assert l<=c-k and c+k<=h
                        cnt[0]+=1; return [x[0]+e[0]*(s//2),x[1]+e[1]*(s//2)]+x[2:]
                    def centre(x): x=straight(x); y=diag(x,m//2,tuple(-1 if c>=0 else 1 for c in x[:2])); assert all(abs(c)<=3*m/4 for c in y[:2]); return y
                    x,y=centre(v),centre(w); smax=2*(m//40)
                    if (x[0]+x[1]-y[0]-y[1])%2: q=1 if x[0]<0 else -1; x=[x[0]+q]+x[1:]; cnt[0]+=1
                    while x[:2]!=y[:2]:
                        A,B=y[0]-x[0],y[1]-x[1]; p,q=(A+B)//2,(A-B)//2   # A=p+q, B=p-q: p steps of (1,1), q steps of (1,-1)
                        if abs(p)>=abs(q) and p: z=min(abs(p),smax//2); e=1 if p>0 else -1; x=diag(x,2*z,(e,e))
                        else: z=min(abs(q),smax//2); e=1 if q>0 else -1; x=diag(x,2*z,(e,-e))
                    assert x==y; big=max(big,cnt[0])
            print(f'2  d={d}, k={k}: routes inside Q for m >= {45*k+R}, at most {big} moves and steps: OK')
def part3():
    S={(a,b) for a in range(200) for b in range(402) if inF(a,b)}; st=[(0,0)]; seen={(0,0)}
    while st:
        a,b=st.pop()
        for y in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
            if y in S and y not in seen: seen.add(y); st.append(y)
    # a *-path from the lower to the upper border: the smallest number of sites, by distance of its first site
    from collections import deque
    low=lambda a: min(b for b in range(2*a+2) if inF(a,b)); r=[]
    for a0 in (10,20,40,80,120):
        q=deque([((a0,low(a0)),1)]); vis={(a0,low(a0))}; ans=None
        while q and ans is None:
            (a,b),c=q.popleft()
            if not inF(a,b+1): ans=c; break
            for da,db in itertools.product((-1,0,1),repeat=2):
                y=(a+da,b+db)
                if y in S and y not in vis: vis.add(y); q.append((y,c+1))
        r.append((a0,ans))
    assert seen==S and all(c>=a/3 for a,c in r); print(f'3  F is connected; shortest *-connected cut that starts at the lower border at x_1=t: (t, sites) = {r}: linear in t: OK')
part1(); part2(); part3(); print('ALL CHECKS PASSED')
