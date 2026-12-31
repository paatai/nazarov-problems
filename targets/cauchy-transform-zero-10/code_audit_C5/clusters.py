# Curated by Paata Ivanisvili
# Audit of constructor_C5, Section 5 (Theorem C6): (1) the cluster lemma 5.2 with an own implementation (random bounded e, several Q);
# (2) the constants 0.39, 4, 60 in its proof; (3) the map Phi with (c') on a finite piece of a tree, exact constants of 1.2: iteration to the fixed point,
# then the equation (0.1) is checked directly at all points a_v, z_v, s_v+tau_v tanh j, |j| <= 12 (clusters are cut at |j| = J).
import random
from mpmath import mp, mpf, mpc, nstr, tanh, cosh, sinh, exp, cos, sin, pi
def kernel(dps):
    mp.dps=dps; K=160; rm=[exp(-(2*m+1)) for m in range(int(dps*1.2)+5)]
    P=lambda t:2*sum(r/(1-2*r*cos(t)+r*r) for r in rm); dP=lambda t:-4*sin(t)*sum(r*r/(1-2*r*cos(t)+r*r)**2 for r in rm)
    th=[2*pi*i/K for i in range(K)]; iv=[1/P(t) for t in th]
    g=[sum(v*cos(n*t) for v,t in zip(iv,th))/K for n in range(K//2-20)]
    return g,min(P(t) for t in th),max(abs(dP(t)) for t in th),max(abs(dP(t))/P(t)**2 for t in th),max(iv)
g,Pmin,dPmax,dinv,ivmax=kernel(40)
print('(2) min P = %s (> 0.39), max|P\'| = %s (< 4), max 1/P + 2 max|(1/P)\'| = %s (<= 60), sum|g_n| = %s'%(nstr(Pmin,5),nstr(dPmax,5),nstr(ivmax+2*dinv,5),nstr(abs(g[0])+2*sum(abs(x) for x in g[1:]),5)))
def cluster(e,Q,tau,J,g):                                 # e: list e(s+tau t_j), j=-J..J; returns charges m_j
    c=[cosh(j) for j in range(-J,J+1)]; N=2*J+1; f=[-tau*e[i]/c[i] for i in range(N)]
    suf=[mpf(0)]*(N+3)
    for i in range(N-1,-1,-1): suf[i]=f[i]+suf[i+2]       # suf[i] = f_i+f_{i+2}+...
    lam=lambda i:suf[i+1] if i+1>=0 else suf[(i+1)%2]     # lam_j = f_{j+1}+f_{j+3}+...
    G=len(g)-1; mu=[sum(g[abs(n)]*lam(i-n) for n in range(-G,G+1) if i-n<N) for i in range(N)]
    M=sum(1/x for x in c); b=(Q-sum(m/x for m,x in zip(mu,c)))/M
    return [(b+m)/x for m,x in zip(mu,c)],max(abs(m) for m in mu)
random.seed(4); J=60; tau=mpf('0.01'); worst=0
for Q in (mpf(1),mpf(0),mpf(-3)):
    e=[mpf(random.uniform(-1,1)) for _ in range(2*J+1)]; m,mm=cluster(e,Q,tau,J,g); t=[tanh(j) for j in range(-J,J+1)]
    r=max(abs(sum(m[l]/(tau*(t[j]-t[l])) for l in range(2*J+1) if l!=j)+e[j]) for j in range(J-12,J+13)); worst=max(worst,mm/tau)
    print('(1) Q=%s: |sum m-Q| = %s, max residual for |j|<=12: %s, max|mu^0|/(tau sup|e|) = %s'%(nstr(Q,3),nstr(abs(sum(m)-Q),2),nstr(r,2),nstr(mm/tau/max(abs(x) for x in e),4)))
def fixed(live,dead,end,J,name,steps=4):
    nodes=sorted(live|dead,key=lambda s:(sum(s)+len(s),len(s),s)); n={v:i+1 for i,v in enumerate(nodes)}; par=lambda v:v[:-1]
    mp.dps=3*sum(12*(4+i) for i in n.values())+200; t=[tanh(j) for j in range(-J,J+1)]; c=[cosh(j) for j in range(-J,J+1)]; M=sum(1/x for x in c)
    eps={v:mpf(10)**-(4+n[v]) for v in nodes}; x={}; d={}; de={}; ta={}; rho={}; w={}; last=None
    for v in nodes:
        if v==(): d[v]=mpf(1); x[v]=mpf(0)
        else: rho[v]=eps[v]**3*last; d[v]=eps[v]**3*rho[v]; x[v]=w[par(v)]+rho[v]
        de[v]=eps[v]**3*d[v]; ta[v]=eps[v]**3*de[v]; w[v]=x[v]-d[v]/4; last=ta[v]
    ch={v:[u for u in nodes if u and par(u)==v] for v in nodes}; lam={}; M0={():mpf(1)}; B={}
    for v in nodes:
        lc=[u for u in ch[v] if u in live]
        for i,u in enumerate(lc): lam[u]=mpf(2)**-(min(i+1,len(lc)-1) if len(lc)>1 else 0); M0[u]=lam[u]*M0[v]/5
        if v in live: B[v]=M0[v] if v in end else 4*M0[v]/5
        else: p=par(v); B[v]=d[v]*(M0[p]/(5*rho[v]) if p in live else B[p]/(5*d[p]))
    pts=[(v,k) for v in nodes for k in (['a','z'] if v not in end else [])+list(range(2*J+1))]
    pos={(v,k):x[v]+(-de[v] if k=='a' else de[v] if k=='z' else d[v]+ta[v]*t[k]) for v,k in pts}
    nu={(v,k):(mpf(0) if k in ('a','z') else B[v]/(M*c[k])) for v,k in pts}
    inP={v:[p for p in pts if p[0][:len(v)]==v] for v in nodes}
    for it in range(steps):
        mass={v:sum(nu[p] for p in inP[v]) for v in nodes}; seg={v:sum(nu[v,k] for k in range(2*J+1)) for v in nodes}
        G={v:sum(nu[p]/(x[v]-pos[p]) for p in pts if p not in ((v,'a'),(v,'z'))) for v in nodes if v not in end}; Mp={():mpf(1)}; Qn={}; new={}
        for v in nodes:
            if v in end: Qn[v]=Mp[v]
            elif v in live:
                lc=[u for u in ch[v] if u in live]; D=nu[v,'a']+nu[v,'z']+sum(mass[u] for u in ch[v] if u in dead); dE=d[v]*G[v]+seg[v]-4*sum(mass[u] for u in lc)
                for u in lc: Mp[u]=lam[u]*(Mp[v]-D-dE)/5
                Qn[v]=(4*(Mp[v]-D)+dE)/5
            else: Qn[v]=seg[v]+d[v]*(G[v]-(G[par(v)] if par(v) in dead else 0))
            if v not in end:
                o=[p for p in pts if p not in ((v,'a'),(v,'z'))]
                new[v,'z']=2*de[v]**2*sum(nu[p]/((pos[v,'a']-pos[p])*(x[v]-pos[p])) for p in o); new[v,'a']=2*de[v]**2*sum(nu[p]/((pos[v,'z']-pos[p])*(x[v]-pos[p])) for p in o)
            o=[p for p in pts if p[0]!=v or p[1] in ('a','z')]; e=[sum(nu[p]/(pos[v,k]-pos[p]) for p in o) for k in range(2*J+1)]
            for k,m in enumerate(cluster(e,Qn[v],ta[v],J,g)[0]): new[v,k]=m
        ch_,pm=max((abs(new[p]-nu[p])/B[p[0]],str(p)) for p in pts); nu=new; print('   step %d: max change/B_v = %s at %s'%(it+1,nstr(ch_,2),pm))
    chk=[p for p in pts if p[1] in ('a','z') or abs(p[1]-J)<=12]; res=[]
    for p in chk:
        tm=[nu[q]/(pos[p]-pos[q]) for q in pts if q!=p]; res.append((abs(sum(tm))/sum(abs(u) for u in tm),p[1] in ('a','z')))
    print('(3) %s: %d nodes, %d charges, all positive: %s; relative residual of (0.1): pairs %s, cluster points %s; max|Q_v/B_v-1| = %s'%(name,len(nodes),len(pts),all(m>0 for m in nu.values()),nstr(max(a for a,b in res if b),2),nstr(max(a for a,b in res if not b),2),nstr(max(abs(sum(nu[v,k] for k in range(2*J+1))/B[v]-1) for v in nodes),2)))
S=lambda *a:set(a)
fixed(S((),(2,),(3,)),S((1,),(1,1),(1,1,1)),S((2,),(3,)),40,'dead chain of length 3',8)
fixed(S((),(2,),(3,),(2,2),(2,3)),S((1,),(2,1)),S((3,),(2,2),(2,3)),40,'two live generations',5)
