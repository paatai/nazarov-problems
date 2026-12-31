# Curated by Paata Ivanisvili
# Audit of constructor_C5: the exact constants of 1.2 (kap = 1e-4) on finite pieces F of a tree T^ (live and dead nodes), segments as point charges at s_v,
# plain linear algebra with all digits (the map Phi and the expected charges are NOT used in the solution).
# Unknowns: nu(a_v), nu(z_v), Q_v; equations: C(nu)(a_v)=0, C(nu)(z_v)=0, G_v=0, the splitting nu(P_c)/lam_c = const over the live children of v, total mass 1.
# "end" nodes: live nodes at which the piece F is cut off; they carry all their charge in the segment.
import sys
from mpmath import mp, mpf, nstr
def run(live,dead,end,name):
    nodes=sorted(live|dead,key=lambda s:(sum(s)+len(s),len(s),s)); n={v:i+1 for i,v in enumerate(nodes)}; par=lambda v:v[:-1]
    assert all(par(v) in n and n[par(v)]<n[v] for v in nodes if v) and end<=live
    mp.dps=3*sum(12*(4+i) for i in n.values())+300
    eps={v:mpf(10)**-(4+n[v]) for v in nodes}; x={}; d={}; de={}; ta={}; rho={}; w={}; last=None
    for v in nodes:
        if v==(): d[v]=mpf(1); x[v]=mpf(0)
        else: rho[v]=eps[v]**3*last; d[v]=eps[v]**3*rho[v]; x[v]=w[par(v)]+rho[v]
        de[v]=eps[v]**3*d[v]; ta[v]=eps[v]**3*de[v]; w[v]=x[v]-d[v]/4; last=ta[v]
    pts=[]; pos=[]
    for v in nodes:
        for k,p in (('a',x[v]-de[v]),('z',x[v]+de[v]),('s',x[v]+d[v])):
            if k=='s' or v not in end: pts.append((v,k)); pos.append(p)
    N=len(pts); idx={p:i for i,p in enumerate(pts)}; under=lambda v:[i for i,(u,k) in enumerate(pts) if u[:len(v)]==v]
    ch={v:[c for c in nodes if c and par(c)==v] for v in nodes}; lam={}; M0={():mpf(1)}; B={}; E={}
    for v in nodes:
        lc=[c for c in ch[v] if c in live]
        if v in live and v not in end:
            assert lc and all(max(c)>=0 and c[-1]>u[-1] for c in lc for u in ch[v] if u in dead)
            for i,c in enumerate(lc): lam[c]=mpf(2)**-(min(i+1,len(lc)-1) if len(lc)>1 else 0); M0[c]=lam[c]*M0[v]/5
        if v in live: B[v]=M0[v] if v in end else 4*M0[v]/5
        else: p=par(v); E[v]=M0[p]/(5*rho[v]) if p in live else B[p]/(5*d[p]); B[v]=d[v]*E[v]
    A=[]; 
    for v in nodes:
        if v in end: continue
        for q in ('a','z'): i=idx[v,q]; A.append([mpf(0) if j==i else 1/(pos[i]-pos[j]) for j in range(N)]+[mpf(0)])
        A.append([mpf(0) if pts[j] in ((v,'a'),(v,'z')) else 1/(x[v]-pos[j]) for j in range(N)]+[mpf(0)])
        lc=[c for c in ch[v] if c in live] if v in live else []
        for c,e in zip(lc,lc[1:]):
            r=[mpf(0)]*(N+1)
            for j in under(c): r[j]+=1/lam[c]
            for j in under(e): r[j]-=1/lam[e]
            A.append(r)
    A.append([mpf(1)]*(N+1)); assert len(A)==N
    A=[[t/max(abs(u) for u in r[:-1]) for t in r] for r in A]; col=[]; A0=[r[:] for r in A]
    for k in range(N):                                    # elimination with full pivoting after scaling of the columns by the expected sizes is not needed: exact digits
        i,j=max(((i,j) for i in range(k,N) for j in range(N) if j not in col),key=lambda ij:abs(A[ij[0]][ij[1]])); A[k],A[i]=A[i],A[k]; col.append(j); pk=A[k]
        for l in range(N):
            if l!=k and A[l][j]!=0: f=A[l][j]/pk[j]; A[l]=[a-f*b for a,b in zip(A[l],pk)]
    m=[None]*N
    for k in range(N): m[col[k]]=A[k][N]/A[k][col[k]]
    Q={v:m[idx[v,'s']] for v in nodes}; dv=0
    print('%s: %d nodes (%d live, %d dead, %d of them ends), %d digits; all charges positive: %s'%(name,len(nodes),len(live),len(dead),len(end),mp.dps,all(t>0 for t in m)))
    print('   max|Q_v/B_v-1|: live %s, dead %s;  max nu(a_v),nu(z_v) over eps_v B_v: %s'%(nstr(max(abs(Q[v]/B[v]-1) for v in live),3),nstr(max([abs(Q[v]/B[v]-1) for v in dead] or [mpf(0)]),3),nstr(max(m[idx[v,k]]/(eps[v]*B[v]) for v in nodes if v not in end for k in 'az'),3)))
    def out(v): In=set(under(v)); return max(sum(m[j]/abs(pos[i]-pos[j]) for j in range(N) if j not in In) for i in In)
    r1=[out(v)/(3*M0[par(v)]/(5*rho[v])) for v in nodes if v and par(v) in live]; r2=[(out(v)/E[v],n[v]) for v in dead]
    print('   (3.4): O_v/(3M_p/(5rho_v)) <= %s (parent live); O_v/E_v for the dead nodes: %s (bound 5^n(v))'%(nstr(max(r1),4),[nstr(a,4) for a,b in r2]))
    r3=max(max(sum(m[j]/abs(x[v]-pos[j]) for j in range(N) if pts[j] not in ((v,'a'),(v,'z'))),sum(m[j]/abs(x[v]+d[v]-pos[j]) for j in range(N) if pts[j]!=(v,'s')))/(mpf(5)**(n[v]+1)*B[v]/d[v]) for v in nodes if v not in end)
    print('   (3.6): max of both integrals over the bound: %s'%nstr(r3,3))
S=lambda *a:set(a)
run(S((),(3,),(4,),(3,2),(3,3)),S((1,),(2,),(1,1),(1,2),(1,1,1),(1,1,2),(1,1,1,1),(3,1),(3,1,1)),S((4,),(3,2),(3,3)),'tree A (dead chain of length 4)')
run(S((),(2,),(3,),(4,),(2,1),(2,2),(2,1,2),(2,1,3)),S((1,),(1,3),(1,3,1),(2,1,1),(2,1,1,2)),S((3,),(4,),(2,2),(2,1,2),(2,1,3)),'tree B (three live children)')
run(S((),(1,),(1,1),(1,1,1),(1,1,1,1),(2,)),S(),S((1,1,1,1),(2,)),'tree C (only live nodes)')
