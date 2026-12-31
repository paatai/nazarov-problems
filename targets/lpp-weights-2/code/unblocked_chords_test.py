# Curated by Paata Ivanisvili
# Test of (2.2) in constructor_C.md (N211): W_max^K >= W_pi^K + |U|/4, where U is the set of the lower chords (s,t) that are
# not blocked, have length >= m_1+1 and t-1 outside of the union of the atypical intervals (here U covers all such chords);
# also: a disjoint subfamily of the intervals has at least half of the length of the union, and in the triangle case
# (A_sigma reaches level N) the gain is at least N-h. d = 2, M = 1, K = 2, integer weights in units of 1/1000; exact maxima.
# Usage: python3 unblocked_chords_test.py SEED NUMBER [crit]   (crit: only the replacements of the proof give a gain)
# Output: numbers of cases; bad, badsel, badtri count failures; minratio = smallest gain divided by |U|/4.
import random,sys
rng=random.Random(int(sys.argv[1])); T=int(sys.argv[2]); CRIT=len(sys.argv)>3 and sys.argv[3]=='crit'; S=1000; M=S; KK=2*S; tot=dict(rect=0,U=0,maxU=0,bad=0,badsel=0,tri=0,trihit=0,badtri=0,minratio=9e9)
def w(p): 
    x=rng.random(); return min(KK, -int(rng.expovariate(1)*6*S) if x<p else rng.randint(-S,5*S))
for _ in range(T):
    tri=rng.random()<.3; N=rng.choice([12,24,40,60]); st=[]; cur=1; pt=rng.choice([.05,.1,.2,.4])
    while len(st)<N:
        if rng.random()<pt: cur=1-cur
        st.append(cur if not tri else (1 if rng.random()<.93 else 0))
    if rng.random()<.5 and not tri: st=[1-x for x in st]
    P=[(0,0)]
    for x in st: P.append((P[-1][0]+1-x,P[-1][1]+x))
    b,a=P[-1]; g=[r-p for p,r in P]; on={v:h for h,v in enumerate(P)}; pp=rng.choice([.5,.7,.9]); po=rng.choice([.05,.2,.4,.6])
    inQ=(lambda p,r:p+r<=N) if tri else (lambda p,r:p<=b and r<=a)
    Q=[(p,r) for p in range((N if tri else b)+1) for r in range((N if tri else a)+1) if inQ(p,r)]; D={v for v in Q if v[1]-v[0]<g[v[0]+v[1]]}
    if CRIT: W={v:(-(2*S+1) if v in on else (-S if v in D and rng.random()>po else -10**9)) for v in Q}   # path just below -(M+1), good sites exactly -M, the rest forbidden
    else: W={v:w(pp if v in on else po) for v in Q}
    F={}
    for v in sorted(Q,key=sum): F[v]=W[v]+max([F[u] for u in((v[0]-1,v[1]),(v[0],v[1]-1)) if u in F] or [0])
    c=[0]
    for h in range(N+1): c.append(c[-1]+W[P[h]])
    Wpi=c[-1]; m1=rng.choice([2,3,5]); hi=N if tri else N-1; inU=[False]*(N+1)
    for i in range(1,hi+1):
        for j in range(i+m1-1,hi+1):
            if c[j+1]-c[i]>=-(M+S)*(j-i+1):
                for h in range(i,j+1): inU[h]=True
    def reach(s):                                  # sites of D reached by good paths, with the last starting index h
        R={}
        for h in range(s,-1,-1):
            stack=[P[h]]
            while stack:
                v=stack.pop()
                for u in((v[0]+1,v[1]),(v[0],v[1]+1)):
                    if u in D and W[u]>=-M and u not in R: R[u]=h; stack.append(u)
        return R
    if tri:
        w1=N//2
        if g[-1]<=w1 or sum(inU)>=N/8: continue
        s=max(h for h in range(N+1) if g[h]==w1); tot["tri"]+=1; R=reach(s); L=[h for v,h in R.items() if sum(v)==N]
        if L:
            tot["trihit"]+=1; h=min(L)
            if max(F[v] for v in Q if sum(v)==N)<Wpi+S*(N-h): tot["badtri"]+=1
        continue
    I=[]
    for s in range(N):
        if st[s]==1:
            t=next((h for h in range(s+1,N+1) if g[h]==g[s]),None)
            if t and t-s>=m1+1 and not inU[t-1]:
                R=reach(s); best=[(R[v],on[u]) for v in R for u in((v[0]+1,v[1]),(v[0],v[1]+1)) if u in on and on[u]>=t]
                if best: I.append((t,rng.choice(best)))
    tot["rect"]+=1; tot["U"]+=len(I); tot["maxU"]=max(tot["maxU"],len(I))
    if I:
        gain=F[P[-1]]-Wpi; tot["minratio"]=min(tot["minratio"],gain/(S*len(I)/4))
        if 4*gain<S*len(I): tot["bad"]+=1
        # disjoint subfamily of at least half of the length of the union (exact, by dynamic programming)
        J=sorted({x for _,x in I},key=lambda x:x[1]); dp=[(0,0)]
        for k,x in enumerate(J): dp.append(max(dp[-1],(max(d for d in dp if d[1]<=x[0])[0]+x[1]-x[0],x[1]),key=lambda z:(z[0],-z[1])))
        un=len({q for a0,b0 in J for q in range(a0,b0)})
        if 2*dp[-1][0]<un or un<len(I): tot["badsel"]+=1
print(tot)
