# Curated by Paata Ivanisvili
# Paper audit 1 of paper/zygmund-dust-sets: exact integer test of Lemma 4.1, Lemma 4.2 (i)-(iii), Lemma 5.1 (i), (ii) and of (6.1) in the proof of
# Corollary 3, with the constants of the paper and own code. Placements: random, holes straddling an end point of a coarser hole (many holes with
# little new measure), holes at distance exactly r_b from coarser holes or from the complement of I (attached), pairs at cell walls (joined).
# The parent of a cluster is chosen at random among all candidates. Evidence only.
import random, bisect, sys, time
from fractions import Fraction as F
CASES={'a':dict(Q=2,M=2**10,g=F(5,2),lam=F(25,24),om=F(1,1000),eta=F(1,1000),al=F(13,3)),
       'b':dict(Q=8,M=8,g=F(5,2),lam=F(25,24),om=F(19,16),eta=F(5,16),al=F(13,12)),
       'c':dict(Q=256,M=256,g=F(4),lam=F(21,10),om=F(7),eta=F(1,30),al=F(13,384))}
TH0=F(1,10**7)
def union(iv):
    out=[]
    for a,b in sorted(iv):
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def mlen(iv): return sum(b-a for a,b in union(iv))
def run(case,ratios,rhos,M1,full,gap,rnd,D0,R):
    P=CASES[case]; Q,M=P['Q'],P['M']; L=len(rhos); d=[0]*(L+2); d[L]=D0
    for j in range(L-1,0,-1): d[j]=d[j+1]*ratios[j-1]
    I=M1*d[1]; U=I if full else I+gap*d[1]; Y0=None if full else (I,U)      # Y0=[I,U] with U identified with 0
    wrap=lambda a,b:[(a+s,b+s) for s in ((0,) if full else (0,))]
    levels=[[] for _ in range(L+1)]; Ucov=[]; keys=[]; mu=[I]; cnt=[1]
    for j in range(1,L+1):
        ln0=int(rhos[j-1]*d[j]); r=d[j]//6; new=[]; ends=sorted(x for iv in Ucov for x in iv)
        for k in range(I//d[j]):
            if ln0==0 or rnd.random()<.05: continue
            ln=ln0 if rnd.random()<.8 else rnd.randint(1,ln0); lo=k*d[j]; hi=lo+d[j]-ln; m=rnd.random(); p=rnd.randint(lo,hi)
            if m<.35:
                i=bisect.bisect_left(ends,lo); c=[e for e in ends[i:i+6] if e<=lo+d[j]]
                if c: e=rnd.choice(c); p=rnd.choice([e-ln+1,e-1,e-ln//2])
            elif m<.7:
                i=bisect.bisect_left(ends,lo-r-ln); c=[]
                for e in ends[max(0,i-1):i+8]: c+=[e+r,e-r-ln]
                if not full: c+=[r,I-r-ln]
                c=[x for x in c if lo<=x<=hi]
                if c: p=rnd.choice(c)
            elif m<.8: p=lo if k%2 else hi
            p=min(max(p,lo),hi); i=bisect.bisect_right(keys,p)-1
            if i>=0 and Ucov[i][1]>=p+ln: continue                 # contained in coarser holes: deleted
            new.append((p,p+ln))
        levels[j]=new; Ucov=union([tuple(x) for x in Ucov]+new); keys=[x[0] for x in Ucov]; mu.append(I-sum(b-a for a,b in Ucov)); cnt.append(cnt[-1]+len(new))
    if mu[L]==0: return None
    # blocks
    i=L; th=F(0); blocks=[]; b=0
    while True:
        b+=1; e=d[i]; nu=F(10*R*U,mu[i]); g=i
        for gg in range(i-1,-1,-1):
            if nu*(sum(rhos[j-1] for j in range(gg+1,i+1))+th)<=TH0: g=gg
            else: break
        light=g<i and d[g+1]>=M*M*e
        if light: h=g
        else:
            h=0
            for hh in range(i-1,0,-1):
                if d[hh]>=M*e: h=hh; break
        sig=sum(rhos[j-1] for j in range(h+1,i+1)); D=d[h+1]; u=F(D,M) if light else F(e); r=u/6
        blocks.append(dict(b=b,i=i,h=h,light=light,e=e,D=D,r=r,sig=sig,th_prev=th,nu=nu)); th=P['al']*sig+F(5,8)*th; blocks[-1]['th']=th
        if h==0: break
        i=h
    B=len(blocks); lev2b={j:x['b'] for x in blocks for j in range(x['h']+1,x['i']+1)}
    # Lemma 4.1 and (6.1)
    for x in blocks:
        h,i=x['h'],x['i']
        for j in range(h+1,i+1):
            bd=F(mu[h],d[j])+2*(cnt[h]-1); assert len(levels[j])<=bd,'L4.1 (i) count'; assert mu[j-1]-mu[j]<=rhos[j-1]*d[j]*bd<=F(7,2)*rhos[j-1]*mu[h] or rhos[j-1]==0,'L4.1 (i) measure'
        lam=F(25,24) if x['light'] else P['lam']; assert mu[h]<=lam*mu[i],'L4.1 (ii) lambda'; assert cnt[i]*x['e']<=P['g']*mu[i],'L4.1 (ii) N(i)'
    if case!='a':
        for j in range(1,L+1): assert cnt[j]*d[j]<=P['g']*mu[j],'(6.1)'
    # clusters
    clusters=[]                                   # (block, [holes]); parents by index; Y0 has index -1
    bycl=[[] for _ in range(B+1)]
    for x in blocks:
        heavy=not x['light'] and case!='a'; r=x['r']
        for j in range(x['h']+1,x['i']+1):
            hs=sorted(levels[j]); used=[False]*len(hs); prs=[]
            if heavy:
                n=len(hs)
                for a in range(n):
                    nb=a+1 if a+1<n else (0 if full and n>1 else None)
                    if nb is None or nb==a: continue
                    gapd=hs[nb][0]-hs[a][1] if nb>a else hs[nb][0]+U-hs[a][1]
                    if gapd<=r: prs.append((a,nb))
                deg={}
                for a,c in prs: deg[a]=deg.get(a,0)+1; deg[c]=deg.get(c,0)+1
                assert all(v<=1 for v in deg.values()),'a hole joined with two others'
            for a,c in prs: used[a]=used[c]=True; clusters.append((x['b'],[hs[a],hs[c]]))
            for a in range(len(hs)):
                if not used[a]: clusters.append((x['b'],[hs[a]]))
    # parents
    pos={b:[] for b in range(1,B+1)}                 # sorted holes of the block with cluster ids
    for c,(b,hs) in enumerate(clusters):
        for h in hs: pos[b].append((h[0],h[1],c))
    ml={}
    for b in pos: pos[b].sort(); ml[b]=max([q-p for p,q,_ in pos[b]] or [0])
    pk={b:[t[0] for t in pos[b]] for b in pos}
    def near(p,q,b,r):
        res=set()
        for s in ((-U,0,U) if full else (0,)):
            lo=bisect.bisect_left(pk[b],p-r-ml[b]-s); hi=bisect.bisect_right(pk[b],q+r-s)
            for t in pos[b][lo:hi]:
                if t[1]+s>=p-r and t[0]+s<=q+r: res.add(t[2])
        return res
    par={}; free=[]
    for c,(b,hs) in enumerate(clusters):
        r=blocks[b-1]['r']; cand=set()
        for bb in range(b+1,B+1):
            for p,q in hs: cand|=near(p,q,bb,r)
        if not full and any(p<=r or q>=I-r for p,q in hs): cand.add(-1)
        if cand: par[c]=rnd.choice(sorted(cand))
        else: free.append(c)
    kids={}
    for c,pp in par.items(): kids.setdefault(pp,[]).append(c)
    def full_tree(c):
        st=[c]; out=[]
        while st: x=st.pop(); out.append(x); st+=kids.get(x,[])
        return out
    # Lemma 4.2 (i),(ii)
    delta={b:(1+P['om'])*sum(blocks[a-1]['r'] for a in range(1,b)) for b in range(1,B+2)}
    for b in range(1,B+1): assert delta[b]<=P['eta']*blocks[b-1]['r'],'L4.2 (i) delta'
    worst=F(0); ntree=0
    for Y in [-1]*(not full)+list(range(len(clusters))):
        if Y not in kids: continue
        ntree+=1; bY=B+1 if Y==-1 else clusters[Y][0]; Yiv=[(I,U),(0,0)] if Y==-1 else clusters[Y][1]
        chb={}
        for c in kids[Y]: chb.setdefault(clusters[c][0],[]).append(c)
        acc=[]
        for b in range(1,min(bY,B)+1):
            if b-1 in chb:
                for c in chb[b-1]: acc+=[h for z in full_tree(c) for h in clusters[z][1]]
            if not acc: continue
            # (ii): measure of T_b(Y)\Y; on the circle everything is inside [0,U]
            meas=mlen(acc+[tuple(x) for x in Yiv])-mlen([tuple(x) for x in Yiv]); bound=blocks[b-1]['th_prev']*blocks[b-1]['e']
            assert meas<=bound,('L4.2 (ii)',Y,b,meas,float(bound)); worst=max(worst,F(meas,1)/bound if bound else F(0))
            far=0
            for p,q in acc:
                best=None
                for s in ((-U,0,U) if full else (0,)):
                    for y in Yiv: v=max(0,y[0]+s-p,q-y[1]-s,0) if not (y[0]+s<=p and q<=y[1]+s) else 0; best=v if best is None else min(best,v)
                if not full: best=min(best,q if Y==-1 else best)
                far=max(far,best)
            assert far<=delta[b],'L4.2 (i) distance'
    # Lemma 5.1 (i): roots
    root={}
    def rt(c):
        path=[]
        while c in par and c not in root: path.append(c); c=par[c]
        z=root.get(c,(clusters[c][0] if c!=-1 else B+1)) if c!=-1 else B+1
        for x in path: root[x]=z
        return z
    ex=F(1)
    for x in blocks:
        b=x['b']; iv=[h for j in range(1,x['i']+1) for h in levels[j]]
        for c,(bb,hs) in enumerate(clusters):
            if bb<b and (rt(c) if c in par else bb)>=b: iv+=hs
        Eb=I-mlen(iv); assert Eb>=F(4,5)*mu[x['i']],'L5.1 (i)'; ex=min(ex,F(Eb,mu[x['i']]))
        # (ii) for a sample of free clusters
        fr=[c for c in free if clusters[c][0]==b]; rb=x['r']
        for c in rnd.sample(fr,min(len(fr),25)):
            hs=clusters[c][1]; lo=min(p for p,_ in hs) if len(hs)==1 or abs(hs[0][0]-hs[1][0])<U/2 else None
            if lo is None: continue
            hi=max(q for _,q in hs); wlo,whi=lo-F(3,5)*rb,hi+F(3,5)*rb; T=set(full_tree(c)); inW=[]
            for bb in range(1,B+1):
                for z in near(lo,hi,bb,F(3,5)*rb):
                    if (bb>=b) or ((rt(z) if z in par else clusters[z][0])>=b):
                        if case!='a' and not x['light']: assert z in T,'L5.1 (ii): D_b meets W outside T_b(H_0)'
                        inW.append(z)
            m=mlen([(max(p,wlo),min(q,whi)) for z in inW for p,q in clusters[z][1] if q>=wlo and p<=whi])
            if case!='a' and not x['light']: assert m<=(12*x['sig']+6*x['th_prev'])*rb,'L5.1 (ii) measure'
    # Lemma 4.2 (iii)
    if not full:
        iv=[h for c in kids.get(-1,[]) for z in full_tree(c) for h in clusters[z][1]]; u=union(iv+[(0,0),(I,I)]); g=max(u[k+1][0]-u[k][1] for k in range(len(u)-1))
        assert 10*g>=I,'L4.2 (iii)'
    return dict(B=B,light=sum(x['light'] for x in blocks),clusters=len(clusters),trees=ntree,mass=float(worst),E=float(ex),joined=sum(len(h)==2 for _,h in clusters),attached=len(par))
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); T0=time.time(); lim=float(sys.argv[2]); mx={}; n=0
    while time.time()-T0<lim:
        case=rnd.choice('bbbccaL'); full=rnd.random()<.4; gap=rnd.choice([1,2,5]); M1=rnd.choice([1,2,3,4])
        if case=='b': L=rnd.choice([2,3,4,5]); ratios=[rnd.choice([8,8,8,16]) for _ in range(L-1)]; rhos=[rnd.choice([F(1,64)]*4+[F(1,128),F(0)]) for _ in range(L)]; D0=6*8*64*4; M1=min(M1,2) if L==5 else M1
        elif case=='c': L=rnd.choice([1,2,2,3]); ratios=[rnd.choice([256,256,512]) for _ in range(L-1)]; rhos=[rnd.choice([F(1,2)]*3+[F(1,3),F(1,64)]) for _ in range(L)]; D0=6*256*12; M1=1 if L==3 else M1
        elif case=='a': L=rnd.choice([3,6,11,12]); ratios=[2]*(L-1); rhos=[F(1,10**7)]*L; D0=6*1024*10**4; M1=1
        else:      # light blocks in case (b): tiny holes at several consecutive levels, mixed with ordinary levels
            case='b'; L=rnd.choice([4,5]); ratios=[8]*(L-1); rhos=[rnd.choice([F(1,10**9),F(1,10**9),F(1,64)]) for _ in range(L)]; D0=6*8*64*4*10**8; M1=min(M1,2)
        if full and M1==1 and L==1: continue
        r=run(case,ratios,rhos,M1,full,gap,rnd,D0,rnd.choice([1,3]))
        if r is None: continue
        n+=1
        for k,v in r.items(): mx[(case,k)]=(min if k=='E' else max)(mx.get((case,k),v),v)
    print(n,'sets, no violation;',{' '.join(k):v for k,v in sorted(mx.items())})
