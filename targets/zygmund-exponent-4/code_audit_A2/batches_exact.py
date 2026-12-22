# Curated by Paata Ivanisvili
# Exact integer test of (C1)-(C4), Lemma 9, the measure bounds in 4.1 and the chain in 4.3 of constructor_A2.md, for ARBITRARY divisions of the scales
# into batches of consecutive scales (the four statements do not use the thresholds for thin and thick scales). Own code. Evidence only.
import random, bisect, sys
from fractions import Fraction as Fr
def union(iv):
    iv=sorted(iv); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def dist(p,q,T): return min(max(0,q[0]+k-p[1],p[0]-q[1]-k) for k in (-T,0,T))
class Near:
    def __init__(s,T,items): s.T=T; s.items=sorted(items); s.keys=[x[0] for x in s.items]; s.m=max([x[1]-x[0] for x in s.items] or [0])
    def q(s,a,b,r):
        res=[]
        for k in (-s.T,0,s.T):
            lo=bisect.bisect_left(s.keys,a-r-s.m-k); hi=bisect.bisect_right(s.keys,b+r-k); res+=[x for x in s.items[lo:hi] if x[1]+k>=a-r and x[0]+k<=b+r]
        return res
def run(rnd,L,Qs,M,circle,mode,n_pts):
    d=[0]*(L+2); d[L]=256
    for j in range(L-1,0,-1): d[j]=d[j+1]*Qs[j-1]
    I=M*d[1]; T=I if circle else (M+rnd.choice([1,3,9]))*d[1]
    cuts=sorted(rnd.sample(range(1,L),rnd.randint(0,L-1))) if L>1 else []; B=[]; p=1
    for c in cuts+[L]: B.append(list(range(p,c+1))); p=c+1
    batch={j:i+1 for i,b in enumerate(B) for j in b}; dB=[None]+[d[b[0]] for b in B]; dp=[d[1]]+[d[b[-1]+1] for b in B]
    holes=[]; ends=[]
    for j in range(1,L+1):
        new=[]; mx=d[j]//64; rad=dB[batch[j]]//4
        for k in range(I//d[j]):
            c=k*d[j]; ln=rnd.choice([mx,mx,rnd.randint(1,mx)]); lo,hi=c,c+d[j]-ln; m=mode if mode<4 else rnd.randint(0,3)
            if rnd.random()<.1: continue
            p=rnd.randint(lo,hi)
            if m==1: p=hi if k%2==0 else lo
            if m in(2,3) and ends:
                i=bisect.bisect(ends,c); g=rad+(0 if m==2 else 1); cand=[q for e in ends[max(0,i-3):i+3] for q in(e+g,e-g-ln) if lo<=q<=hi]
                if cand: p=rnd.choice(cand)
            new.append((p,p+ln,j))
        holes+=new; ends=sorted(set(ends+[e for h in new if batch[h[2]]<batch.get(j+1,0) or True for e in h[:2]]))
    mu=I-sum(b-a for a,b in union([h[:2] for h in holes])); A=Fr(I,mu)
    if not (all(q>=16*A for q in Qs) and 4*d[1]<=mu): return None
    n=rnd.choice([8,12,20]); comps=[]; root=[]                # comps (a,b,batch,cluster)
    if not circle: comps.append((I-T,0,0,0)); root.append(((I-T,0),0))
    for i in range(1,len(B)+1):
        N=Near(T,comps); r=dB[i]//4; add=[]
        for h in holes:
            if batch[h[2]]==i:
                nb=[x for x in N.q(h[0],h[1],r) if dist(h,x,T)<=r]
                if nb: add.append((h[0],h[1],i,rnd.choice(nb)[3]))
                else: add.append((h[0],h[1],i,len(root))); root.append((h[:2],i,h[2]))
        comps+=add
    byc={}
    for x in comps: byc.setdefault(x[3],[]).append(x)
    far=0
    for i in range(len(B)+1):                                   # (C1)
        for k,cs in byc.items():
            if root[k][1]<=i:
                low=[y for y in cs if y[2]<=i]
                for x in cs:
                    if x[2]>i:
                        m=min(max(0,y[0]+s-x[0],x[1]-y[1]-s) for y in low for s in(-T,0,T)); far=max(far,Fr(m,dp[i])); assert 100*m<=31*dp[i],'C1'
    okA=[h[:2] for h in holes]; hull={}
    for k,ro in enumerate(root):
        if ro[1]>=1:
            e=Fr(35*dp[ro[1]],100); hull[k]=(ro[0][0]-e,ro[0][1]+e)
            for x in byc[k]: assert any(hull[k][0]<=x[0]+s and x[1]+s<=hull[k][1] for s in(-T,0,T)),'C2'
    G2=0; three=0; nn=0
    for i in range(1,len(B)+1):
        lower=Near(T,[x for x in comps if x[2]<i]); UB=Near(T,[x for x in comps if root[x[3]][1]<=i]); e=Fr(35*dp[i],100)
        V=union([(h[0]-e,h[1]+e) for h in holes if batch[h[2]]==i]); VN=Near(T,[tuple(v) for v in V]); da=dB[i]
        for k,hu in hull.items():
            if root[k][1]==i:
                assert not lower.q(hu[0],hu[1],Fr(da,10)+Fr(31*dp[i],100)),'C3'
                for x in UB.q(hu[0],hu[1],Fr(da,10)):          # (C4): the part of x within da/10 of the hull lies in V_B
                    for s in(-T,0,T):
                        a=max(x[0]+s,hu[0]-Fr(da,10)); b=min(x[1]+s,hu[1]+Fr(da,10))
                        if a<=b: assert any(v[0]+u<=a and b<=v[1]+u for v in VN.q(a,b,0) for u in(-T,0,T)),'C4'
        # Lemma 9, second claim: hulls of later batches do not meet components from batches <= i
        low2=Near(T,[x for x in comps if x[2]<=i])
        for k,hu in hull.items():
            if root[k][1]>i: assert not low2.q(hu[0],hu[1],0),'Lemma 9'
        # Lemma 9, first claim: E and hulls of later batches cover I minus U_B
        cov=Near(T,[tuple(v) for v in union([(Fr(x[0]),Fr(x[1])) for x in comps if root[x[3]][1]<=i]+[hu for k,hu in hull.items() if root[k][1]>i])])
        for h in holes: assert any(v[0]+s<=h[0] and h[1]<=v[1]+s for v in cov.q(h[0],h[1],0) for s in(-T,0,T)),'Lemma 9, covering'
        # 4.1 near Z, and near Z_B for one-scale batches
        nt=Fr(da)/(128*A); Z=union([x[:2] for x in comps if x[2]<i]); a=B[i-1][0]
        if Z:
            g=[(Z[q][1],Z[(q+1)%len(Z)][0]+(T if q==len(Z)-1 else 0)) for q in range(len(Z))]; w=Fr(31*dp[i],100)+nt
            m=sum(min(2*w,max(0,v-u)) for u,v in g); assert 100*m<=(2 if a==1 else 1)*mu,'4.1 near Z'
        if len(B[i-1])==1:
            j=B[i-1][0]; ZB=[h for h in holes if h[2]==j]; w=Fr(31*d[j+1],100)+nt; assert 100*2*w*len(ZB)<=6*mu,'4.1 near Z_B'
            t=nt/n; ks=[k for k,ro in enumerate(root) if ro[1]==i]; eta=Fr(1,64)+(Fr(d[j+1],d[j])); Nj=256*A*n*eta+2
            S=25600*I*n; ts=200*d[j]*mu; assert t*S==ts         # all lengths times S are integers
            eS=35*d[j+1]*(S//100); VS=Near(T*S,[(int(v[0]*S),int(v[1]*S)) for v in V]); US=Near(T*S,[(x[0]*S,x[1]*S) for x in comps if root[x[3]][1]<=i])
            for k in rnd.sample(ks,min(len(ks),n_pts)):         # 4.3: chain of positions in V_B
                h=root[k][0]; p,q=h[0]*S-eS,h[1]*S+eS; x=rnd.choice([p,q,p+(q-p)*rnd.randint(0,1000)//1000]); inV=lambda y:bool(VS.q(y,y,0)); Gs={0}; nn+=1
                for sg in(1,-1):
                    last=0; l=0
                    while l-last<n:
                        l+=1
                        if inV(x+sg*l*ts): Gs.add(sg*l); last=l
                        assert l<40*128*A*n,'chain does not stop'
                assert len(Gs)<=Nj and max(abs(l) for l in Gs)*t*5<=d[j],'4.3'; G2=max(G2,len(Gs)); arcs={v for l in Gs for v in VS.q(x+l*ts,x+l*ts,0)}; three=max(three,len(arcs)); assert len(arcs)<=2,'4.3 arcs'
                for l in {q0 for g0 in Gs for q0 in range(g0-n,g0+n+1)}-Gs: assert not US.q(x+l*ts,x+l*ts,0),'4.3 neighbour not known'
    return dict(A=float(A),holes=len(holes),clusters=len(root),batches=len(B),C1=float(far),G=G2,arcs=three,fill=nn)
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); tot=skip=0; mx={}
    for _ in range(int(sys.argv[2])):
        L=rnd.choice([1,2,3,3,4] if len(sys.argv)<4 else list(range(1,int(sys.argv[3])+1))); Qs=[rnd.choice([17,18,20]) if L<4 else 17 for _ in range(L-1)]; M=rnd.choice([5,6,8]) if L<4 else 5
        if L==4: Qs=[17,17,rnd.choice([17,18])]
        r=run(rnd,L,Qs,M,rnd.random()<.5,rnd.randint(0,4),5)
        if r is None: skip+=1; continue
        tot+=1
        for k,v in r.items(): mx[k]=max(mx.get(k,0),v)
        print(tot,'L',L,'Q',Qs,'M',M,{k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()},flush=True)
    print('configurations',tot,'skipped',skip,'all assertions hold; maxima',mx)
