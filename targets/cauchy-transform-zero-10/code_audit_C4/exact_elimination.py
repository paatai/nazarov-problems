# Curated by Paata Ivanisvili
# Audit of constructor_C4: the numbers EXACTLY as in Section 1, 6 nodes, plain Gauss elimination with all digits; no use of g, pi or of the proof in the elimination.
import sys, random
sys.set_int_max_str_digits(0)
from mpmath import mp, mpf, nstr, log10, floor
nodes=[(),(1,),(2,),(1,1),(1,2),(2,1)][:int(sys.argv[1]) if len(sys.argv)>1 else 5]
def conf():
    kap=mpf(1)/1000; eps={v:kap*mpf(2)**-(i+1) for i,v in enumerate(nodes)}; a={():mpf(0)}; d={():mpf(1)}; R={():eps[()]}; rho={}; mu=R[()]
    for c in nodes[1:]:
        p=c[:-1]; rho[c]=eps[c]*mu**2; d[c]=eps[c]*rho[c]**2; R[c]=eps[c]*d[c]**2; a[c]=a[p]+d[p]+R[p]+rho[c]; mu=min(mu,R[c])
    return a,d,R,rho
mp.dps=50; a,d,R,rho=conf(); mp.dps=int(-3*log10(min(d.values())))+100; a,d,R,rho=conf(); print('nodes',len(nodes),'digits',mp.dps)
pos=lambda x:a[x[0]]+(d[x[0]] if x[1]=='z' else 0)
def solve(P,U,b):                                         # equations at P, unknowns U, right side b; complete pivoting by rows
    n=len(P); A=[[mpf(0) if x==y else 1/(pos(x)-pos(y)) for y in U]+[b[i]] for i,x in enumerate(P)]; col=[]
    for k in range(n):
        i,j=max(((i,j) for i in range(k,n) for j in range(n) if j not in col),key=lambda ij:abs(A[ij[0]][ij[1]])); A[k],A[i]=A[i],A[k]; col.append(j)
        for l in range(n):
            if l!=k and A[l][j]!=0:
                f=A[l][j]/A[k][j]; A[l]=[x-f*y for x,y in zip(A[l],A[k])]
    s=[None]*n
    for k in range(n): s[col[k]]=A[k][n]/A[k][col[k]]
    return s
P=[(v,k) for v in nodes for k in 'az']; random.seed(5)
s=solve(P,P,[mpf(random.uniform(-1,1)) for _ in P]); print('finite tree: ||m||/d_o =',nstr(sum(abs(t) for t in s),8),'(Lemma 1: <= 4)')
br=max((v for v in nodes if len(v)==max(map(len,nodes))),key=nodes.index); BR=[br[:k] for k in range(len(br)+1)]
P2=[x for x in P if x!=(br,'z')]; a0=((),'a'); X=[x for x in P2 if x!=a0]; m=dict(zip(X,solve(X,X,[-1/(pos(x)-pos(a0)) for x in X]))); m[a0]=mpf(1)
g={a0:mpf(1)}; sg={a0:1}
for v,w in zip(BR,BR[1:]): g[w,'a']=g[v,'z']=g[v,'a']*(R[v]+rho[w])/d[v]; sg[w,'a']=sg[v,'a']; sg[v,'z']=-sg[v,'a']
for c in nodes:
    if c in BR: continue
    v=c[:-1]
    if v in BR: b=(BR[len(v)+1],'a'); q=a[c]-a[b[0]]
    else: b=(v,'z'); q=R[v]
    g[c,'a']=g[c,'z']=d[c]*g[b]/abs(q); sg[c,'z']=sg[b]*(1 if q>0 else -1); sg[c,'a']=-sg[c,'z']
print('branch',br,'cut at its last point a_K (odd number of points): max|sig m/g-1| =',nstr(max(abs(m[x]*sg[x]/g[x]-1) for x in P2),6),'(3.2: <= 0.1)')
f=[m[x]/(pos(a0)-pos(x)) for x in X]; print('   equation at a_0 (not imposed): |sum|/sum of moduli =',nstr(abs(sum(f))/sum(abs(t) for t in f),3),'; sum|m| =',nstr(sum(abs(t) for t in m.values()),8))
