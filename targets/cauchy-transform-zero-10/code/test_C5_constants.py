# Curated by Paata Ivanisvili
# Theorem C5 with the exact constants of the text (kap = 1e-4, eps_v = kap 10^-n, every number = eps^3 times the one before).
# Truncated trees: some live nodes are "open" (segment only, no pair: there the branch goes on), a live node has its live children in the list,
# with equal shares. Point charges at s_v replace the segments (tau_v/d_v = eps^6). Compared: charge / expected charge B_v for all nodes.
from mpmath import mp, mpf, matrix, lu_solve
def run(nodes,live,openn):
    mp.dps=60+int(9.1*sum(4+i for i in range(1,len(nodes)+1)))*2
    x={():mpf(0)}; d={():mpf(1)}; rho={}; dl={}; eps={}; last=None
    for i,v in enumerate(nodes,1):
        eps[v]=mpf(10)**(-4-i); e3=eps[v]**3
        if v: p=v[:-1]; rho[v]=e3*last; d[v]=e3*rho[v]; x[v]=x[p]-d[p]/4+rho[v]
        dl[v]=e3*d[v]; last=e3*dl[v]
    kids=lambda v:[c for c in nodes if len(c)==len(v)+1 and c[:-1]==v]
    lk=lambda v:[c for c in kids(v) if c in live]
    pn=[v for v in nodes if v not in openn]; s={v:x[v]+d[v] for v in nodes}
    M={():mpf(1)}; B={}; E={}
    for v in nodes:
        if v in live:
            for c in lk(v): M[c]=M[v]/5/len(lk(v))
            B[v]=M[v] if v in openn else M[v]*4/5
        else:
            p=v[:-1]; E[v]=M[p]/5/rho[v] if p in live else B[p]/5/d[p]; B[v]=d[v]*E[v]
    # unknowns: pair masses, charge of dead nodes, for live nodes with a pair: cluster charge of every live child = common value; total charge of the root cluster = 1 (scaled at the end)
    unk=[(v,k) for v in pn for k in 'azQ']; ix={u:i for i,u in enumerate(unk)}
    src=[(s[()],mpf(1),None)]
    for v in pn: src+=[(x[v]-dl[v],mpf(1),(v,'a')),(x[v]+dl[v],mpf(1),(v,'z'))]
    for v in nodes:
        if v==(): continue
        src.append((s[v],mpf(1),(v[:-1],'Q')) if v in live else (s[v],mpf(1),(v,'Q')))
    n=len(unk); A=matrix(n,n); b=matrix(n,1); r=0
    for v in pn:
        for pt,skip in ((x[v]-dl[v],'a'),(x[v]+dl[v],'z'),(x[v],'az')):
            for (y,c,u) in src:
                if u is not None and u[0]==v and u[1] in skip: continue
                if u is None: b[r]-=c/(pt-y)
                else: A[r,ix[u]]+=c/(pt-y)
            r+=1
    S=lu_solve(A,b); Q={():mpf(1)}
    for v in nodes:
        if v: Q[v]=S[ix[(v[:-1],'Q')]] if v in live else S[ix[(v,'Q')]]
    tot=sum(Q.values())+sum(S[ix[(v,k)]] for v in pn for k in 'az')
    ok=all(t>0 for t in S)
    dev={v:float(Q[v]/tot/B[v]-1) for v in nodes}
    pr=max(float(S[ix[(v,k)]]/(tot*eps[v]*B[v])) for v in pn for k in 'az')
    return mp.dps,ok,max(abs(t) for t in dev.values()),pr,dev
tests={'A':([(),(1,),(2,),(3,),(1,1),(2,1),(1,1,1)],{(),(3,)},{(3,)}),
 'B':([(),(1,),(2,),(1,1),(2,1),(2,2),(1,1,1),(2,1,1)],{(),(2,),(2,2)},{(2,2)}),
 'C':([(),(1,),(2,),(3,),(2,1),(2,2),(1,1),(2,3)],{(),(2,),(3,),(2,2),(2,3)},{(3,),(2,2),(2,3)})}
for k,(nodes,live,openn) in tests.items():
    # in a tree with unequal sub-branches the two live siblings have different cluster charges; equal charges Q are imposed, so B is adapted only for trees A, B
    dps,ok,m,pr,dev=run(nodes,live,openn)
    print(k,'digits',dps,'all charges > 0:',ok,' max |charge/B - 1| = %.3g'%m,' max pair mass/(eps B) = %.3g'%pr)
    if m>1e-2: print('   ',{str(v):round(t,4) for v,t in dev.items()})
