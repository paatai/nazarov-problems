# Curated by Paata Ivanisvili
"""Hostile audit A: tests of the deterministic steps in the proof of Theorem 1 (own code, standard library; nothing imported from code_A).
 A  Lemma 3.1: for random open paths s all bumps are listed, k bumps with disjoint supports and i<=n-2k-1 are chosen as in the text, and for ALL subsets J the path t^J is built;
    checked: t^J is an open self-avoiding path with n sites from 0, contains exactly the inserted sites of J, and the 2^k paths are different.  Also the counts "support meets at most 8d(d-1) others".
 B  Lemma 3.2: for random paths without shortcuts: at most two excluded directions at every step (so e_i exists for d>=3), a site z is used by at most 4d indices i;
    the number of closed sites next to s is at least (number of failing i)/(4d).  For d=2 the count of steps without an admissible e_i is reported (staircase: all of them).
 C  Section 3.4: for random finite connected sets C in Z^d: G = boundary of the filled set C', *-connected, |G|>=|C'|^{(d-1)/d}, k+k'<=|G|-1 on every axis.
 D  the numerical inequalities with q=q_0(d): union bound of Lemma 3.2 <= e^{-n}, the sum in 3.4 <= e^{-B}, first n for which they hold.
usage: python3 check_theorem1.py [seed]"""
import itertools, math, random, sys
rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def units(d): return [tuple((s if i==j else 0) for i in range(d)) for j in range(d) for s in (1,-1)]
add=lambda x,y: tuple(a+b for a,b in zip(x,y)); sub=lambda x,y: tuple(a-b for a,b in zip(x,y)); dot=lambda x,y: sum(a*b for a,b in zip(x,y))
def rand_path(d,n,opn,bias=None,noshort=False,tries=400):
    """random self-avoiding open path with n sites from 0 (backtracking); noshort: free of shortcuts; bias: preference for sites with many neighbours on the path (compact paths)"""
    U=units(d); o=(0,)*d
    for _ in range(tries):
        s=[o]; S={o}; steps=0
        while len(s)<n and steps<40*n:
            steps+=1; c=[]
            for u in U:
                y=add(s[-1],u)
                if y in S or not opn(y): continue
                nb=sum(add(y,v) in S for v in U)
                if noshort and nb>1: continue
                c.append((nb,y))
            if not c:
                r=min(len(s)-1,rnd.randint(1,6))
                for _ in range(r): S.discard(s.pop())
                continue
            y=max(c,key=lambda t:(t[0],rnd.random()))[1] if bias and rnd.random()<bias else rnd.choice(c)[1]
            s.append(y); S.add(y)
        if len(s)==n: return s
    return None
def env(d,q):
    m={(0,)*d:True}
    def f(x):
        if x not in m: m[x]=rnd.random()>=q
        return m[x]
    return f
def partA():
    cnt=0; kmax=0; paths=0; touch={}
    for d,q,n,runs in ((2,.05,60,60),(3,.05,60,80),(3,.3,45,60),(4,.1,40,40)):
        U=units(d); worst=0
        for r in range(runs):
            opn=env(d,q); s=rand_path(d,n,opn,bias=rnd.choice((0,0,.5,.9)))
            if s is None: continue
            paths+=1; S=set(s)
            B=[(i,e) for i in range(1,n) for e in U if dot(e,sub(s[i],s[i-1]))==0 and all(opn(add(z,e)) and add(z,e) not in S for z in (s[i-1],s[i]))]      # i counts from 1
            supp={b:frozenset((s[b[0]-1],s[b[0]],add(s[b[0]-1],b[1]),add(s[b[0]],b[1]))) for b in B}; assert len(set(supp.values()))==len(B)
            if B: worst=max(worst,max(sum(1 for c in B if c!=b and supp[b]&supp[c]) for b in rnd.sample(B,min(5,len(B)))))
            sel=[]; used=set()
            for b in rnd.sample(B,len(B)):
                if not supp[b]&used: sel.append(b); used|=supp[b]
            assert len(sel)>=len(B)//(8*d*d); k=len(sel)//4
            good=[b for b in sel if b[0]<=n-2*k-1]; assert len(good)>=k; k=min(k,9); good=[b for b in sel if b[0]<=n-2*k-1]; ch=sorted(rnd.sample(good,k)) if rnd.random()<.5 else sorted(good)[-k:] if k else []
            res=set()
            for J in itertools.product((0,1),repeat=k):
                at={b[0]:b[1] for b,j in zip(ch,J) if j}; t=[]
                for i in range(1,n+1):
                    t.append(s[i-1])
                    if i in at: t+= [add(s[i-1],at[i]),add(s[i],at[i])]
                assert len(t)==n+2*sum(J) and len(set(t))==len(t); t=t[:n]; T=set(t)
                assert t[0]==(0,)*d and all(opn(x) for x in t) and all(sum(abs(c) for c in sub(x,y))==1 for x,y in zip(t,t[1:]))
                for b,j in zip(ch,J): assert ((add(s[b[0]-1],b[1]) in T) and (add(s[b[0]],b[1]) in T)) if j else (add(s[b[0]-1],b[1]) not in T)
                res.add(tuple(t))
            assert len(res)==2**k; cnt+=2**k; kmax=max(kmax,k)
        touch[d]=(worst,8*d*(d-1))
    print(f'A  Lemma 3.1: {paths} random open paths (d=2,3,4), all subsets J of up to {kmax} bumps, {cnt} paths t^J: open, self-avoiding, different, J recovered: OK; largest number of supports met / bound 8d(d-1): {touch}')
def partB():
    out={}
    for d,n,runs in ((3,60,300),(4,60,120),(5,50,60),(2,60,200)):
        U=units(d); ex=mult=0; noe=steps=0; P=0
        for r in range(runs):
            s=rand_path(d,n,lambda x:True,noshort=True,bias=rnd.choice((0,.5,1)))
            if s is None: continue
            P+=1; S=set(s); pos={x:i for i,x in enumerate(s)}
            assert all(abs(pos[add(x,u)]-i)==1 for i,x in enumerate(s) for u in U if add(x,u) in S)
            use={}
            for i in range(n-1):
                b=sub(s[i+1],s[i]); steps+=1; orth=[e for e in U if dot(e,b)==0]; bad=[e for e in orth if add(s[i],e) in S or add(s[i+1],e) in S]; ex=max(ex,len(bad))
                for e in bad: assert (i>0 and e==sub(s[i-1],s[i])) or (i+2<n and e==sub(s[i+2],s[i+1]))
                g=[e for e in orth if e not in bad]
                if not g: noe+=1; continue
                e=rnd.choice(g)
                for z in (add(s[i],e),add(s[i+1],e)): use.setdefault(z,set()).add(i)
            mult=max([mult]+[len(v) for v in use.values()]); assert d==2 or len(use)<=2*d*n
            # random closed set: failing indices against closed sites
            cl={z for z in use if rnd.random()<.3}; fail={i for z in cl for i in use[z]}; assert len(cl)>=len(fail)/(4*d)
        out[d]=dict(paths=P,excluded=ex,multiplicity=mult,bound=4*d,steps_without_e=noe,steps=steps)
    st=[(k//2+k%2,k//2) for k in range(40)]; S=set(st)
    bad=sum(1 for i in range(1,38) if all(add(st[i],e) in S or add(st[i+1],e) in S for e in units(2) if dot(e,sub(st[i+1],st[i]))==0))
    print('B  Lemma 3.2:',out); print(f'   d=2, staircase: {bad} of 37 inner steps have no admissible direction (so the lemma needs d>=3)')
def partC():
    tot=0; worst=9; pos=9
    for d,runs,sizes in ((2,300,(1,60)),(3,300,(1,120)),(4,60,(1,60))):
        U=units(d); star=[e for e in itertools.product((-1,0,1),repeat=d) if any(e)]
        for r in range(runs):
            m=rnd.randint(*sizes); C={(0,)*d}; mode=rnd.random()
            while len(C)<m:
                x=rnd.choice(tuple(C)); y=add(x,rnd.choice(U))
                if y in C: continue
                nb=sum(add(y,u) in C for u in U)
                if mode<.4 and nb>1 and rnd.random()<.97: continue
                C.add(y)
            if mode>.7:                                                     # shell with a hole
                R=rnd.randint(1,3 if d<4 else 1); C={x for x in itertools.product(range(-R,R+1),repeat=d) if max(map(abs,x))==R}; C|={tuple([k]+[0]*(d-1)) for k in range(0,R+1)}
            lo=[min(x[i] for x in C)-2 for i in range(d)]; hi=[max(x[i] for x in C)+2 for i in range(d)]
            st=[tuple(lo)]; Uinf={tuple(lo)}
            while st:
                x=st.pop()
                for u in U:
                    y=add(x,u)
                    if y not in Uinf and y not in C and all(a<=b<=c for a,b,c in zip(lo,y,hi)): Uinf.add(y); st.append(y)
            box=1
            for a,b in zip(lo,hi): box*=b-a+1
            G={y for y in Uinf if any(add(y,u) in C for u in U)}; Cp=box-len(Uinf)
            Cf=[x for x in itertools.product(*[range(a,b+1) for a,b in zip(lo,hi)]) if x not in Uinf]; Fs=set(Cf); assert len(Cf)==Cp>=len(C)
            assert G=={y for x in Cf for u in U for y in (add(x,u),) if y not in Fs}
            g0=next(iter(G)); seen={g0}; st=[g0]
            while st:
                x=st.pop()
                for e in star:
                    y=add(x,e)
                    if y in G and y not in seen: seen.add(y); st.append(y)
            assert seen==G; worst=min(worst,len(G)/Cp**((d-1)/d)); assert len(G)>=Cp**((d-1)/d)-1e-9
            for i in range(d):
                k=next(k for k in range(1,99) if tuple(k*(j==i) for j in range(d)) in G); kk=next(k for k in range(1,99) if tuple(-k*(j==i) for j in range(d)) in G); assert k+kk<=len(G)-1; pos=min(pos,len(G)-1-k-kk)
            tot+=1
    print(f'C  Section 3.4: {tot} random finite connected sets (d=2,3,4; with holes): G is the boundary of the filled set, *-connected, |G|/|C\'|^((d-1)/d) >= {worst:.3f}, smallest |G|-1-(k+k\') = {pos}: OK')
def partD():
    for d in (3,4,5,10):
        lq=-10*d-9*d*math.log(2*d)-math.log(18*math.e*d*d); lx=lq+math.log(18*math.e*d*d); assert lx<math.log(.5)
        f=lambda n: math.log(2)+(n-1)*math.log(2*d)+n/(9*d)*lx                                                # log of the union bound
        n1=next(n for n in range(18,10**6) if all(f(m)<=-m for m in (n,2*n,10*n,1000*n))); lth=math.log(math.e)+d*math.log(3)+lq; assert lth<=-2
        g=lambda B: math.log(sum(b*math.exp((b-B)*lth) for b in range(B,B+60)))+B*lth; b1=next(B for B in range(1,99) if all(g(b)<=-b for b in range(B,B+200)))
        n2=next(n for n in range(1,10**9,1000) if n/(64*d*d)-2>=n/(65*d*d)); print(f'D  d={d}: log10 q_0 = {lq/math.log(10):.1f}; union bound <= e^-n for n >= {n1}; sum over b >= B at most e^-B for B >= {b1}; 2^(n/(64d^2)-2) >= 2^(n/(65d^2)) for n >= {8320*d*d} (search: {n2})')
partA(); partB(); partC(); partD(); print('ALL CHECKS PASSED')
