# Curated by Paata Ivanisvili
# Theorem D (point charges on trees): node v has two points a_v < z_v = a_v+d_v; children c of v sit at a_c = w_v+rho_c, w_v = z_v+R_v.
# Test 1: finite tree, all pairs complete: the matrix (1/(x-y)) is invertible, the response to a field |E|<=1 is <= 4 d_v.
# Test 2: a branch whose last node has only its point a (odd number of points): the kernel vector has the predicted signs and sizes g(x).
# (Scales milder than in the proof, to keep the number of digits small.)
from mpmath import mp, mpf, matrix, lu_solve, fabs, sign, log10
import random
nodes=[(),(1,),(2,),(1,1),(1,2),(2,1)]
def conf():
    kap=mpf(1)/1000; eps={v:kap/2**(i+1) for i,v in enumerate(nodes)}
    a={():mpf(0)}; d={():mpf(1)}; R={():eps[()]}; rho={}; mu=R[()]
    for v in nodes[1:]:
        p=v[:-1]; rho[v]=eps[v]*mu; d[v]=eps[v]*rho[v]**2; R[v]=eps[v]*d[v]**2
        a[v]=a[p]+d[p]+R[p]+rho[v]; mu=min(mu,R[v])
    return a,d,R,rho,mu
mp.dps=60; mu=conf()[4]; mp.dps=int(-4*log10(mu))+50
a,d,R,rho,mu=conf(); print('digits:',mp.dps)
pos=lambda x: a[x[0]]+(d[x[0]] if x[1]=='z' else 0)
def solve(eqs,unk,rhs):
    A=matrix(len(eqs),len(unk))
    for i,x in enumerate(eqs):
        for j,y in enumerate(unk):
            if x!=y: A[i,j]=1/(pos(x)-pos(y))
    return lu_solve(A,rhs)
P=[(v,k) for v in nodes for k in 'az']; random.seed(3)
m=solve(P,P,matrix([mpf(random.uniform(-1,1)) for _ in P]))
print('Test 1: sum|m|/d_root =',mp.nstr(sum(fabs(t) for t in m),8),'(bound 4)')
br=[(),(1,),(1,1)]; P2=[x for x in P if x!=((1,1),'z')]; a0=((),'a'); X=[x for x in P2 if x!=a0]
s=solve(X,X,matrix([-1/(pos(x)-pos(a0)) for x in X])); m={x:s[i] for i,x in enumerate(X)}; m[a0]=mpf(1)
g={a0:mpf(1)}; sg={a0:1}
for v,w in zip(br,br[1:]):
    g[(w,'a')]=g[(v,'z')]=g[(v,'a')]*(R[v]+rho[w])/d[v]; sg[(w,'a')]=sg[(v,'a')]; sg[(v,'z')]=-sg[(v,'a')]
for v in nodes:
    if v in br: continue
    p=v[:-1]
    if p in br[:-1]: w=br[br.index(p)+1]; q=a[v]-a[w]; e=g[(w,'a')]/fabs(q); s0=sg[(w,'a')]*int(sign(q))
    else: e=g[(p,'z')]/R[p]; s0=sg[(p,'z')]
    g[(v,'a')]=g[(v,'z')]=d[v]*e; sg[(v,'z')]=s0; sg[(v,'a')]=-s0
print('Test 2: max |sg m/g - 1| =',mp.nstr(max(fabs(m[x]*sg[x]/g[x]-1) for x in P2),5))
print('   force at a_0 (not imposed):',mp.nstr(sum(m[x]/(pos(a0)-pos(x)) for x in X),5),'; sum|m| =',mp.nstr(sum(fabs(t) for t in m.values()),10))
