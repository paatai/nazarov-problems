# Curated by Paata Ivanisvili
# Theorem C4 with the exact constants of the text (kap = 1/1000, rho = eps mu^2, d = eps rho^2, R = eps d^2).
# For several trees and branches: ratio of the two sides of (3.3), |th_x|/(2 eps'_x), and the worst case of ||m||_1/d_o in Lemma 1.
from mpmath import mp, mpf, fabs, log10, matrix, lu_solve
import itertools
def conf(nodes):
    kap=mpf(1)/1000; eps={v:kap/2**(i+1) for i,v in enumerate(nodes)}
    a={():mpf(0)}; d={():mpf(1)}; R={():eps[()]}; rho={}; mu=R[()]
    for v in nodes[1:]:
        p=v[:-1]; rho[v]=eps[v]*mu**2; d[v]=eps[v]*rho[v]**2; R[v]=eps[v]*d[v]**2
        a[v]=a[p]+d[p]+R[p]+rho[v]; mu=min(mu,R[v])
    return eps,a,d,R,rho
def run(nodes,br):
    mp.dps=50; e,a,d,R,rho=conf(nodes); mp.dps=int(-5*log10(d[nodes[-1]]))+60; e,a,d,R,rho=conf(nodes)
    pos=lambda x:a[x[0]]+(d[x[0]] if x[1]=='z' else 0)
    P=[(v,k) for v in nodes for k in 'az']; n=len(P)
    # Lemma 1, worst case
    cols=[]
    for j in range(n):
        A=matrix(n,n)
        for i in range(n):
            for k in range(n):
                if i!=k: A[i,k]=1/(pos(P[i])-pos(P[k]))
        b=matrix(n,1); b[j]=-1; cols.append(lu_solve(A,b))
    B=[[cols[j][i] for j in range(n)] for i in range(n)]
    worst=max(sum(abs(sum(float(B[i][j])*s[j] for j in range(n))) for i in range(n)) for s in itertools.product((1,-1),repeat=n))
    # (3.3) for the branch br (its last node has only the point a)
    last=br[-1]; Q=[x for x in P if x!=(last,'z')]; star={}; pi={}; g={((),'a'):mpf(1)}; ep={}
    for v,w in zip(br,br[1:]):
        star[(v,'z')]=(w,'a'); star[(w,'a')]=(v,'z'); pi[(v,'z')]=pi[(w,'a')]=(v,'a')
        g[(v,'z')]=g[(w,'a')]=g[(v,'a')]*(R[v]+rho[w])/d[v]; ep[(v,'z')]=ep[(w,'a')]=e[v]+e[w]
    for c in nodes:
        if c in br: continue
        p=c[:-1]; star[(c,'a')]=(c,'z'); star[(c,'z')]=(c,'a')
        if p in br[:-1]: q=(br[br.index(p)+1],'a'); E=g[q]/fabs(pos((c,'a'))-pos(q))
        elif p in br: return None
        else: q=(p,'z'); E=g[q]/R[p]
        for k in 'az': pi[(c,k)]=q; g[(c,k)]=d[c]*E; ep[(c,k)]=e[p]
    r1=r2=mpf(0)
    for x in star:
        xs=star[x]; de=fabs(pos(x)-pos(xs))
        S=sum(g[y]/fabs(pos(xs)-pos(y)) for y in Q if y not in (x,xs,pi[x]))
        r1=max(r1,de*S/(7*ep[x]*g[x])); r2=max(r2,fabs(de*g[pi[x]]/fabs(pos(xs)-pos(pi[x]))/g[x]-1)/(2*ep[x]))
    return mp.dps,worst,float(r1),float(r2),float(sum(g.values()))
tests=[([(),(1,),(2,),(1,1)],[(),(1,),(1,1)]),([(),(1,),(2,),(3,)],[(),(2,)]),([(),(1,),(2,),(3,)],[(),(3,)]),([(),(1,),(2,),(3,)],[(),(1,)]),
       ([(),(1,),(2,),(1,1)],[(),(2,)]),([(),(1,),(1,1),(1,1,1)],[(),(1,),(1,1),(1,1,1)]),([(),(1,),(2,),(2,1)],[(),(1,)]),([(),(1,),(2,),(1,1),(1,2)],[(),(2,)])]
for nodes,br in tests:
    r=run(nodes,br); print(nodes,'branch',br[-1],': digits %d; Lemma 1 worst ||m||/d_o = %.4f (<=4); (3.3) ratio %.3g (<=1); th ratio %.3g (<=1); sum g = %.4f (<=2)'%r)
