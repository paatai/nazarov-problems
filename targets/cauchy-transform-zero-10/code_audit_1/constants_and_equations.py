# Curated by Paata Ivanisvili
# Audit of constructor_C1 (N054), Sections 2, 4.6, 8 on a small finite forest, in high precision.
# Mode A ("text"): the numbers exactly as defined in Section 2 (kap = 1e-3, M(eta) := 100/eta as a stand-in): sizes (2.1), (2.2) only.
# Mode B ("mild"): the same definitions, but K_c = 1000 and r_c = 1e-30 min(1, e_u, 1/L_u of earlier u): Lemma 3, signs in 8.2, (8.4), (8.6), (8.8).
import sys
from mpmath import mp, mpf, sqrt, nstr
sys.set_int_max_str_digits(0)
mode=sys.argv[1] if len(sys.argv)>1 else 'mild'
kap=mpf(1)/1000; Lam=kap**-2
nodes=[(1,()),(2,()),(1,(1,)),(1,(2,)),(1,(1,1)),(1,(1,2)),(1,(1,1,1))]
mp.dps=40 if mode=='text' else 14000
eps={u:kap*mpf(2)**-(i+1) for i,u in enumerate(nodes)}; par=lambda u:(u[0],u[1][:-1])
T=nodes[2:]; r,rho,d,K,L,e,mu={},{},{},{},{},{},{}; m=kap
for u in nodes:
    if u[1]==(): L[u]=Lam; e[u]=kap**6
    else:
        v=par(u); mu[u]=m
        if mode=='text': K[u]=(100/eps[u])/eps[u]; r[u]=(eps[u]*m/K[u])**10
        else: K[u]=mpf(1000); r[u]=m*mpf(10)**-30
        x=4*L[v]*r[u]                                     # x = (rho/r)^2 solves x = 4 L_v r (1-x)^{3/2}
        for _ in range(3000):
            xo=x; x=4*L[v]*r[u]*sqrt(1-x)**3
            if abs(x-xo)<=abs(x)*mpf(10)**(5-mp.dps): break
        rho[u]=r[u]*sqrt(x); d[u]=K[u]*rho[u]; L[u]=rho[u]**2/(4*sqrt(d[u]**2-rho[u]**2)**3); e[u]=eps[u]*r[u]**2*rho[u]
    m=min(m,e[u],1/L[u])
S=lambda x:nstr(x,3)
print(mode,': (2.1) max d_c/r_c = %s, max 1/(r_c L_c) = %s, min L_c/L_v = %s; smallest e = 1e%d'%(S(max(d[u]/r[u] for u in T)),S(max(1/(r[u]*L[u]) for u in T)),S(min(L[u]/L[par(u)] for u in T)),int(mp.log10(min(e.values())))))
if mode=='text': sys.exit()
pos=lambda j,s:sum((r[(j,s[:k])]+d[(j,s[:k])] for k in range(1,len(s)+1)),mpf(0))
def zh(v,u): return pos(*v)-(pos(*par(u))+r[u])           # z_v - h_u (same root)
def zz(v,u): return pos(*v)-pos(*u)
def SS(w,u): return sqrt(w*w-rho[u]**2)*(1 if w>0 else -1)
g1=lambda u,v:1/(((zh(v,u)+SS(zh(v,u),u))/rho[u])**2-1)   # g_u'(z_v)
g2=lambda u,v:-rho[u]**2/(4*SS(zh(v,u),u)**3)             # g_u''(z_v)/2
b={v:Lam-sum((e[u]**2/(zz(v,u)*(zz(v,u)**2+e[u]**2)) for u in nodes if u!=v and u[0]==v[0]),mpf(0)) for v in nodes}
#   (log-derivatives of the hole factors P_c at z_v are below 4^{-2 n(1)...}, see (3.3): left out)
print('Lemma 3: b_v r_v+1 =',[S(b[v]*r[v]+1) for v in T],' roots b_v/Lam-1 =',S(b[nodes[0]]/Lam-1))
print("8.2: max |g_c''(z_v)/(2L_v)-1| over children c of v: %s; max |g_v''(z_v)/(2L_v)+1|: %s"%(S(max(abs(g2(u,par(u))/L[par(u)]-1) for u in T)),S(max(abs(g2(u,u)/L[u]+1) for u in T))))
same=lambda v:[u for u in T if u[0]==v[0]]; rest=lambda v:[u for u in same(v) if u!=v and par(u)!=v]
print('(8.4): r_v sum|g_u\'\'(z_v)/2| =',[S(sum((abs(g2(u,v)) for u in rest(v)),mpf(0))*r[v]) for v in T])
G1={(u,v):g1(u,v) for v in nodes for u in same(v)}; G2={(u,v):g2(u,v) for v in nodes for u in same(v)}
desc=lambda a,u:a[0]==u[0] and u[1][:len(a[1])]==a[1]     # u >= a
fp=lambda y,v:1+sum((y[u]*G1[u,v] for u in same(v)),mpf(0))
q=lambda y,v:(sum((y[u]*G2[u,v] for u in rest(v)),mpf(0))-b[v]*fp(y,v))/L[v]+(1 if v[1]==() else 0)
def solve(cut):                                           # cut: the branch 1,1,1 is cut off after depth 3, no equation at its last node
    BR={(1,(1,)*n) for n in range(4)} if cut else set(); last=(1,(1,1,1)); y={u:mpf(0) for u in T}
    for it in range(6000):
        Q={v:mpf(0) if (cut and v==last) else q(y,v) for v in nodes}; new={}
        for v in T: new[v]=1-sum(Q[u] for u in nodes if desc((1,()),u) and not desc(v,u)) if v in BR else sum(Q[u] for u in nodes if desc(v,u))
        ch=max(abs(new[u]-y[u]) for u in T); y=new
        if ch<mpf(10)**(-mp.dps+100): break
    return y,it
for cut in (True,False):
    y,it=solve(cut); print('branch cut at depth 3, no equation at its last node:' if cut else 'finite tree, all equations of non-roots:','%d iterations'%it)
    print('   y =',{''.join(map(str,u[1])):nstr(y[u],8) for u in T})
    for v in nodes:
        if v[0]==1:
            lhs=sum((y[u]*G2[u,v] for u in same(v)),mpf(0)); rhs=b[v]*fp(y,v)
            print("   node '%s': f''/2 / (b f') - 1 = %s"%(''.join(map(str,v[1])),S(lhs/rhs-1)))
