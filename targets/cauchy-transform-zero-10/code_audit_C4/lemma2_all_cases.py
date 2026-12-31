# Curated by Paata Ivanisvili
# Audit of constructor_C4: the numbers EXACTLY as in Section 1 (kap = 1/1000), on finite trees with many nodes; all differences x-y are computed
# along the paths (common increments cancel exactly), exponents are big integers. Checked: (1.1), (1.2), (3.2), (3.3) in all four cases,
# sum g <= 2, the fixed point t of 3.2, all equations including the one at a_0, and Lemma 1 for random fields.
import sys, random, itertools
from mpmath import mp, mpf, nstr
mp.dps=80; kap=mpf(1)/1000
def enum(depth,width):                                    # every node after its parent and its elder siblings
    S=[s for n in range(depth+1) for s in itertools.product(range(1,width+1),repeat=n)]
    return sorted(S,key=lambda s:(sum(s)+len(s),len(s),s))
def numbers(nodes):
    eps={u:kap*mpf(2)**-(i+1) for i,u in enumerate(nodes)}; d={():mpf(1)}; R={():eps[()]}; rho={}; mu=R[()]
    for c in nodes[1:]: rho[c]=eps[c]*mu**2; d[c]=eps[c]*rho[c]**2; R[c]=eps[c]*d[c]**2; mu=min(mu,R[c])
    return eps,d,R,rho
def make(T,d,R,rho):
    memo={}
    def rel(p,x):                                         # position of x=(u,kind) minus a_p, for u >= p
        u,k=x
        if (p,x) in memo: return memo[p,x]
        if u==p: v=d[p] if k=='z' else mpf(0)
        else: c=u[:len(p)+1]; v=d[p]+R[p]+rho[c]+rel(c,x)
        memo[p,x]=v; return v
    def diff(x,y):                                        # x-y
        u,w=x[0],y[0]; n=0
        while n<min(len(u),len(w)) and u[n]==w[n]: n+=1
        p=u[:n]; zx=len(u)>n or x[1]=='z'; zy=len(w)>n or y[1]=='z'
        def r1(z,q): return R[p]+rho[z[0][:n+1]]+rel(z[0][:n+1],z) if len(q)>n else mpf(0)      # relative to z_p
        if zx and zy:
            if len(u)>n and len(w)>n: c,e=u[:n+1],w[:n+1]; return (rho[c]-rho[e])+(rel(c,x)-rel(e,y))
            return r1(x,u)-r1(y,w)
        return rel(p,x)-rel(p,y)
    return diff
def test_branch(nodes,T,br):
    eps,d,R,rho=numbers(nodes); diff=make(T,d,R,rho); K=len(br)-1; last=br[-1]
    P=[(v,k) for v in T for k in 'az' if not v[:len(last)]==last]+[(last,'a')]      # branch cut: of v_K only the point a_K, no descendants
    D={(x,y):diff(x,y) for x in P for y in P if x!=y}; assert all(D[x,y]==-D[y,x]!=0 for x,y in D)
    inP=lambda x,v:x[0][:len(v)]==v; bset=set(br); idx={v:i for i,v in enumerate(br)}
    ok11=all(0<=(D[x,(v,'a')] if x!=(v,'a') else 0)<=2*d[v] and (x==(v,'a') or D[x,(v,'a')]>=d[v]) and (x[0]==v or D[x,(v,'z')]>=R[v]) for v in T if v!=last and v[:len(last)]!=last for x in P if inP(x,v))
    ok12=True
    for x,y in D:
        u,w=x[0],y[0]; n=0
        while n<min(len(u),len(w)) and u[n]==w[n]: n+=1
        if len(u)>n and len(w)>n: ok12&=abs(D[x,y])>=max(rho[u[:n+1]],rho[w[:n+1]])/2
    a0=((),'a'); star={}; pi={}; g={a0:mpf(1)}; ep={}; case={}
    for k in range(K):
        a,z,b=(br[k],'a'),(br[k],'z'),(br[k+1],'a'); star[z],star[b]=b,z; pi[z]=pi[b]=a; g[z]=g[b]=g[a]*D[b,z]/d[br[k]]; ep[z]=ep[b]=eps[br[k]]+eps[br[k+1]]; case[z]='z_k'; case[b]='a_{k+1}'
    for c in sorted(T,key=len):
        if c in bset or c[:len(last)]==last: continue
        a,z,v=(c,'a'),(c,'z'),c[:-1]; star[a],star[z]=z,a; ep[a]=ep[z]=eps[v]
        if v in bset: q=(br[idx[v]+1],'a'); Ec=g[q]/abs(D[a,q]); w='child of v_k, '+('elder' if rho[c]>rho[q[0]] else 'younger')+' than v_{k+1}'
        else: q=(v,'z'); Ec=g[q]/R[v]; w='child of v off the branch'
        pi[a]=pi[z]=q; g[a]=g[z]=d[c]*Ec; case[a]=case[z]=w
    X=[x for x in P if x!=a0]; assert all(pi[x] not in (x,star[x]) for x in X)
    q={x:D[x,star[x]]/D[star[x],pi[x]] for x in X}; th={x:abs(q[x])*g[pi[x]]/g[x]-1 for x in X}
    r33={}; r32={}
    for x in X:
        s=star[x]; S=sum(g[y]/abs(D[s,y]) for y in P if y not in (x,s,pi[x])); v=abs(D[x,s])*S/(ep[x]*g[x]); r33[case[x]]=max(r33.get(case[x],0),v); r32[case[x]]=max(r32.get(case[x],0),abs(th[x])/ep[x])
    print('nodes %d, points %d, branch %s: (1.1) %s, (1.2) %s, sum g = %s'%(len(T),len(P),br[-1],ok11,ok12,nstr(sum(g.values()),8)))
    for w in r33: print('   %-42s |theta|/eps\' <= %-10s (bound 2)   (3.3): left side/(eps\' g) <= %-10s (bound 7)'%(w,nstr(r32[w],3),nstr(r33[w],3)))
    sig={a0:1}; order=sorted(X,key=lambda x:0); 
    def ch(x):
        out=[]
        while x!=a0: out.append(x); x=pi[x]
        return out
    chain={x:ch(x) for x in X}
    for x in sorted(X,key=lambda x:len(chain[x])): sig[x]=(1 if q[x]>0 else -1)*sig[pi[x]]
    t={x:mpf(0) for x in P}; coef={x:[(y,sig[y]*g[y]/D[star[x],y]*D[x,star[x]]*sig[x]/g[x]) for y in P if y not in (x,star[x],pi[x])] for x in X}
    for it in range(60):
        J={x:th[x]*(1+t[pi[x]])+sum(c*(1+t[y]) for y,c in coef[x]) for x in X}
        new={x:sum(J[y] for y in chain[x]) for x in X}; new[a0]=mpf(0); ch_=max(abs(new[x]-t[x]) for x in P); t=new
        if ch_<mpf(10)**-75: break
    m={x:sig[x]*g[x]*(1+t[x]) for x in P}
    res=max(abs(sum(m[y]/D[x,y] for y in P if y!=x))/sum(abs(m[y]/D[x,y]) for y in P if y!=x) for x in X)
    f0=[m[y]/D[a0,y] for y in P if y!=a0]
    print('   fixed point after %d steps: ||t|| = %s (bound 0.1), sum|m| = %s; max relative residual of the equations on X %s;\n   equation at a_0 (not imposed): |f(a_0)|/sum of moduli = %s'%(it+1,nstr(max(abs(v) for v in t.values()),5),nstr(sum(abs(v) for v in m.values()),6),nstr(res,2),nstr(abs(sum(f0))/sum(abs(v) for v in f0),2)))
def test_finite(nodes,T,seed):
    eps,d,R,rho=numbers(nodes); diff=make(T,d,R,rho); P=[(v,k) for v in T for k in 'az']; D={(x,y):diff(x,y) for x in P for y in P if x!=y}; random.seed(seed)
    E={x:mpf(random.choice([-1,1])) if seed%2 else mpf(random.uniform(-1,1)) for x in P}; m={x:mpf(0) for x in P}
    for it in range(80):                                  # block Gauss-Seidel by pairs, parents first
        ch_=mpf(0)
        for v in sorted(T,key=len):
            a,z=(v,'a'),(v,'z'); fa=E[a]+sum(m[y]/D[a,y] for y in P if y not in (a,z)); fz=E[z]+sum(m[y]/D[z,y] for y in P if y not in (a,z))
            na,nz=-fz*D[z,a],-fa*D[a,z]; ch_=max(ch_,abs(na-m[a])/d[v]/max(1,abs(fa),abs(fz)),abs(nz-m[z])/d[v]/max(1,abs(fa),abs(fz))); m[a],m[z]=na,nz
        if ch_<mpf(10)**-70: break
    worst=max(sum(abs(m[x]) for x in P if x[0][:len(v)]==v)/(4*d[v]*max(abs(E[x]+sum(m[y]/D[x,y] for y in P if y[0][:len(v)]!=v)) for x in P if x[0][:len(v)]==v)) for v in T)
    print('Lemma 1, %d nodes, random field: steps %d, ||m||/d_o = %s; max over v of ||m||_{X_v}/(4 d_v sup|field from outside|) = %s (bound 1)'%(len(T),it+1,nstr(sum(abs(v) for v in m.values()),6),nstr(worst,4)))
if __name__=='__main__':
    nodes=enum(4,3); T=nodes
    test_branch(nodes,T,[(),(2,),(2,1),(2,1,3),(2,1,3,2)])
    test_branch(nodes,T,[(),(3,),(3,3),(3,3,3)])
    test_branch(nodes,T,[(),(1,),(1,1),(1,1,1),(1,1,1,1)])
    for s in (1,2,3): test_finite(enum(3,3),enum(3,3),s)
