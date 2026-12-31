# Curated by Paata Ivanisvili
# Positive charges on the real line: node v = tight pair a_v < z_v (midpoint x_v) + a free charge Q_v (short segment, here a point) at s_v = x_v+d_v;
# children c sit at x_c = w_v+rho_c, w_v = x_v-d_v/4 (to the LEFT of the pair). Tree closed upwards: children k >= k0 of a live node are live.
# Unknown for every node with a pair: m_a, m_z and Q_v (dead node) or the common factor q_v of the live children (live node).
from mpmath import mp, mpf, matrix, lu_solve
mp.dps=120
live={(),(2,),(3,),(2,1),(2,2)}; openn={(3,),(2,1),(2,2)}             # open live nodes: free charge only (the branch goes on there)
nodes=[(),(0,),(1,),(2,),(0,0),(3,),(0,1),(2,0),(1,0),(2,1),(0,1,0),(2,2)]
x={():mpf(0)}; d={():mpf(1)}; rho={}; last=mpf(1)/4; de={}
for v in nodes:
    if v: p=v[:-1]; rho[v]=last/1000; d[v]=rho[v]/1000; x[v]=x[p]-d[p]/4+rho[v]; last=d[v]
    de[v]=d[v]/1000; last=de[v]
s={v:x[v]+d[v] for v in nodes}; pn=[v for v in nodes if v not in openn]
def kids(v): return [c for c in nodes if len(c)==len(v)+1 and c[:-1]==v]
# columns: charges as combinations of unknowns
unk=[(v,k) for v in pn for k in ('a','z','Q')]; idx={u:i for i,u in enumerate(unk)}
def sources():                                                          # list of (position, coefficient, unknown or None)
    out=[(s[()],mpf(1),None)]
    for v in pn: out+= [(x[v]-de[v]/2,mpf(1),(v,'a')),(x[v]+de[v]/2,mpf(1),(v,'z'))]
    for v in nodes:
        if v==(): continue
        if v in live:
            p=v[:-1]; k0=min(c[-1] for c in kids(p) if c in live); out.append((s[v],mpf(2)**(-(v[-1]-k0+1)),(p,'Q')))
        else: out.append((s[v],mpf(1),(v,'Q')))
    return out
src=sources(); n=len(unk); A=matrix(n,n); b=matrix(n,1); r=0
for v in pn:
    for pt,skip in ((x[v]-de[v]/2,('a',)),(x[v]+de[v]/2,('z',)),(x[v],('a','z'))):
        for (y,c,u) in src:
            if u is not None and u[0]==v and u[1] in skip: continue
            t=c/(pt-y)
            if u is None: b[r]-=t
            else: A[r,idx[u]]+=t
        r+=1
S=lu_solve(A,b)
print('all charges positive:',all(S[i]>0 for i in range(n)))
for v in pn:
    print(v,'live' if v in live else 'dead','Q or factor: %s'%mp.nstr(S[idx[(v,'Q')]],6),' m_a %s m_z %s'%(mp.nstr(S[idx[(v,'a')]],4),mp.nstr(S[idx[(v,'z')]],4)))
for v in nodes:                                                         # predicted sizes for dead nodes
    if v in live: continue
    p=v[:-1]
    pred=d[v]*sum((S[idx[(p,'Q')]]*mpf(2)**(-(c[-1]-2+1 if p==() else c[-1]-1+1)))/(x[v]-s[c]) for c in kids(p) if c in live) if p in live else d[v]*S[idx[(p,'Q')]]/d[p]/5
    print('  dead',v,'Q/predicted =',mp.nstr(S[idx[(v,'Q')]]/pred,8))
