# Curated by Paata Ivanisvili
# Exact integer test of Lemma 5 (i)-(iv), Step 1, Step 2 (measure) and Step 3 (positions) of constructor_A.md, with own code.
# Lengths are integers; the finest cell has the length 256. Placements: random, linked pairs at cell walls, chains at distance exactly d_j/4 (attached)
# or d_j/4+1 (not attached) from coarser components. Evidence only.
import random, bisect, sys
from fractions import Fraction as Fr
def union(iv):
    iv=sorted(iv); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def meas(iv): return sum(b-a for a,b in iv)
def dist(p,q,T): # distance of closed arcs p=(a,b), q=(c,d) on the circle of length T
    return min(max(0,q[0]+k-p[1],p[0]-q[1]-k) for k in (-T,0,T))
class Near: # sorted components, query those within r of an arc (circle of length T)
    def __init__(s,T): s.T=T; s.items=[]; s.maxlen=0
    def build(s,items):
        s.items=sorted(items); s.keys=[x[0] for x in s.items]; s.maxlen=max([x[1]-x[0] for x in s.items] or [0])
    def query(s,a,b,r):
        res=[]
        for k in (-s.T,0,s.T):
            lo=bisect.bisect_left(s.keys,a-r-s.maxlen-k); hi=bisect.bisect_right(s.keys,b+r-k)
            res+=[x for x in s.items[lo:hi] if x[1]+k>=a-r and x[0]+k<=b+r]
        return res
def run(rnd,L,Qs,M,circle,mode,R,n_pts):
    d=[0]*(L+2); d[L]=256
    for j in range(L-1,0,-1): d[j]=d[j+1]*Qs[j-1]
    I=M*d[1]; T=I if circle else (M+rnd.choice([1,3,9]))*d[1]
    holes=[]; ends=[]; cell={}   # hole=(a,b,level); cell[hole]=index of its cell
    for j in range(1,L+1):
        new=[]; mx=d[j]//64
        for k in range(I//d[j]):
            c=k*d[j]; ln=rnd.choice([mx,mx,rnd.randint(1,mx)]); lo,hi=c,c+d[j]-ln; m=mode if mode<4 else rnd.randint(0,3)
            if rnd.random()<.1: continue
            p=rnd.randint(lo,hi)
            if m==1: p=hi if k%2==0 else lo
            if m in(2,3) and ends:
                i=bisect.bisect(ends,c); cand=[]; g=d[j]//4+(0 if m==2 else 1)
                for e in ends[max(0,i-3):i+3]: cand+= [e+g,e-g-ln]
                cand=[q for q in cand if lo<=q<=hi]
                if cand: p=rnd.choice(cand)
            new.append((p,p+ln,j)); cell[(p,p+ln,j)]=k
        holes+=new; ends=sorted(set(ends+[e for h in new for e in h[:2]]))
    U=union([(a,b) for a,b,_ in holes]); mu=I-meas(U); A=Fr(I,mu)
    if not (all(q>=8*A for q in Qs) and 4*d[1]<=mu): return None
    n=int(8*R*T/Fr(mu)); Y0=(I-T,0) if not circle else None      # arc [I,T] = [I-T,0] mod T
    comps=[]; cl=[]                                   # comps: (a,b,level,cluster)
    if Y0: comps.append((Y0[0],Y0[1],0,0)); cl.append(dict(root=0,comp=[(Y0[0],Y0[1],0)],g=[(Y0[0],Y0[1])]))
    for j in range(1,L+1):
        N=Near(T); N.build(comps); lev=sorted(h for h in holes if h[2]==j); dl=d[j]//4; assert 4*dl==d[j]
        par=list(range(len(lev)))
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for i in range(len(lev)):
            q=(i+1)%len(lev)
            if q!=i and dist(lev[i],lev[q],T)<=dl: par[f(i)]=f(q)
        gr={}
        for i,h in enumerate(lev): gr.setdefault(f(i),[]).append(h)
        add=[]
        for g in gr.values():
            assert len(g)<=2,'Lemma 5(i)'
            if len(g)==2: assert abs(cell[g[0]]-cell[g[1]]) in (1,I//d[j]-1)
            near=[x for h in g for x in N.query(h[0],h[1],dl) if dist(h,x,T)<=dl]
            if near: k=rnd.choice(near)[3]
            else: k=len(cl); cl.append(dict(root=j,comp=[],g=[(h[0],h[1]) for h in g]))
            cl[k]['comp']+=g; add+=[(h[0],h[1],j,k) for h in g]
        comps+=add
    far=0
    for c in cl:                                      # (ii)
        for s in range(max(c['root'],0),L):
            low=[x for x in c['comp'] if x[2]<=s]
            for x in c['comp']:
                if x[2]>s:
                    m=min(max(0,y[0]+k-x[0],x[1]-y[1]-k) for y in low for k in(-T,0,T)); far=max(far,Fr(m,d[s+1])); assert 100*m<=61*d[s+1],'Lemma 5(ii)'
    for r in range(1,L+1):                            # (iii)
        N=Near(T); N.build([x for x in comps if cl[x[3]]['root']<=r]); H=Near(T); H.build([(a-Fr(65*d[r+1],100),b+Fr(65*d[r+1],100),k) for k,c in enumerate(cl) if c['root']==r for a,b in c['g']])
        for k,c in enumerate(cl):
            if c['root']==r:
                for g in c['g']:
                    assert not [x for x in N.query(g[0],g[1],Fr(16*d[r],100)) if x[3]!=k],'Lemma 5(iii)'
                    assert not [x for x in H.query(g[0],g[1],Fr(16*d[r],100)) if x[2]!=k],'Lemma 5(iii), hull'
    # Steps 1-3
    known_holes=[]; ex_max=0; cntG=0; posmax=0; nn=0
    for r in range(L,0,-1):
        UR=union([(x[0],x[1]) for x in comps if cl[x[3]]['root']<=r]); URN=Near(T); URN.build([tuple(x) for x in UR]); lam=Fr(d[r])/(128*A); t=lam/n
        hulls=[(k,[(a-Fr(65*d[r+1],100),b+Fr(65*d[r+1],100)) for a,b in c['g']]) for k,c in enumerate(cl) if c['root']==r]
        # Step 1: A_{r+1} = I minus U_r : filled hulls of roots > r do not meet U_r, and together with E they cover I minus U_r
        for a,b in known_holes: assert not [x for x in URN.query(a,b,0)],'Step 1, hull meets U_r'
        cov=union([(Fr(a),Fr(b)) for a,b in UR]+[(Fr(a),Fr(b)) for a,b in known_holes]); cv=Near(T); cv.build([tuple(x) for x in cov])
        for h in holes: assert any(x[0]+k<=h[0] and h[1]<=x[1]+k for x in cv.query(h[0],h[1],0) for k in(-T,0,T)),'Step 1, hole not covered'
        # Step 2: measure of {x not in U_r : (x,x+lam] meets U_r}
        g=[(UR[i][1],UR[(i+1)%len(UR)][0]+(T if i==len(UR)-1 else 0)) for i in range(len(UR))]; ex=sum(min(lam,max(0,b-a)) for a,b in g)
        assert ex<=2*(Fr(61*d[r+1],100)+lam)*(1+sum(Fr(I,d[j]) for j in range(1,r+1))),'Lemma 5(iv)'; assert 2*ex<=mu; ex_max=max(ex_max,ex/mu)
        Nr=256*A*n*(sum([Fr(max(h[1]-h[0] for h in holes if h[2]==r),d[r])])+(Fr(13*d[r+1],10*d[r])))+2
        S=12800*I*n; ts=100*d[r]*mu; assert t*S==ts         # all lengths times S are integers
        US=Near(T*S); US.build([(u*S,v*S) for u,v in UR]); e=65*d[r+1]*(S//100)
        for k,hs in rnd.sample(hulls,min(len(hulls),n_pts)):
            hs2=[(u*S-e+s,v*S+e+s) for u,v in cl[k]['g'] for s in(-T*S,0,T*S)]; inH=lambda y:any(p<=y<=q for p,q in hs2); a,b=rnd.choice(cl[k]['g']); a=a*S-e; b=b*S+e; x=rnd.choice([a,b,a+(b-a)*rnd.randint(0,1000)//1000])
            lm=(d[r]*S)//(2*ts); G=[l for l in range(-lm,lm+1) if inH(x+l*ts)]; assert 0 in G and len(G)<=Nr,'|G|'; Gs=set(G); cntG=max(cntG,len(G)); posmax=max(posmax,Fr(max(abs(l) for l in G)*ts,d[r]*S)); nn+=1
            for l in {v for g0 in (min(G),max(G)) for v in range(g0-n,g0+n+1)}|{v for i in range(len(G)-1) if G[i+1]-G[i]>1 for v in list(range(G[i]+1,min(G[i]+n+1,G[i+1])))+list(range(max(G[i]+1,G[i+1]-n),G[i+1]))}:
                if l in Gs: continue
                y=x+l*ts; assert not US.query(y,y,0),'Step 3: neighbour position not known'
        known_holes+= [h for _,hs in hulls for h in hs]
    return dict(n=n,A=float(A),clusters=len(cl),holes=len(holes),chain=float(far),excl=float(ex_max),G=cntG,pos=float(posmax),att=sum(len(c['comp']) for c in cl)-len(cl),fill=nn)
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); tot=0; skip=0; mx={}
    for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
        L=rnd.choice([1,2,2,3,3,4]); lo=9; Qs=[rnd.choice([9,9,10,13,16]) if L<4 else 9 for _ in range(L-1)]; M=rnd.choice([5,6,8,12] if L<4 else [5,6])
        res=run(rnd,L,Qs,M,rnd.random()<.5,rnd.randint(0,4),rnd.choice([1,1,2]),6)
        if res is None: skip+=1; continue
        tot+=1
        for k,v in res.items(): mx[k]=max(mx.get(k,0),v)
        print(trial+1,'L',L,'Q',Qs,'M',M,{k:(round(v,3) if isinstance(v,float) else v) for k,v in res.items()},flush=True)
    print('configurations',tot,'skipped (hypotheses not satisfied)',skip,'all assertions hold; maxima:',mx)
