"""Lattice model of Proposition C: (1) breadth-first search for the cluster against the exploration by rows and columns;
(2) Monte Carlo of the exact chain (P,Q): P(reach P+Q >= T) * T^eta. Evidence only."""
import numpy as np
rng=np.random.default_rng(3)
eta=(5-np.sqrt(13+4*np.sqrt(5)))/2
def bfs(al,ga,c):
    n=len(al)
    if not al[c]>ga[c]: return None
    seen={(c,c)}; st=[(c,c)]
    while st:
        i,j=st.pop()
        for u,v in((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if 0<=u<n and 0<=v<n and (u,v) not in seen and al[u]>ga[v]: seen.add((u,v)); st.append((u,v))
    I=[p[0] for p in seen]; J=[p[1] for p in seen]; return min(I),max(I),min(J),max(J)
def explore(al,ga,c):
    n=len(al)
    if not al[c]>ga[c]: return None
    M,m=al[c],ga[c]; Il=Ir=Jl=Jr=c
    while True:
        old=(Il,Ir,Jl,Jr)
        while Ir+1<n and al[Ir+1]>m: Ir+=1; M=max(M,al[Ir])
        while Il-1>=0 and al[Il-1]>m: Il-=1; M=max(M,al[Il])
        while Jr+1<n and ga[Jr+1]<M: Jr+=1; m=min(m,ga[Jr])
        while Jl-1>=0 and ga[Jl-1]<M: Jl-=1; m=min(m,ga[Jl])
        if old==(Il,Ir,Jl,Jr): return old
bad=0
for _ in range(20000):
    n=25; al=rng.random(n); ga=rng.random(n)
    if bfs(al,ga,n//2)!=explore(al,ga,n//2): bad+=1
print("cluster projections, search against exploration: disagreements",bad,"of 20000")
# exact chain
N=4_000_000
g=rng.random(N); a=rng.random(N); keep=a>g; g=g[keep]; a=a[keep]
P=1/g; Q=1/(1-a); xi=np.zeros(len(P)); zeta=np.zeros(len(P))
alive=np.ones(len(P),bool); smax=P+Q
def draw(xi,P,rng):           # R with P(R<=q)=(q+xi)/(q+P)
    u=rng.random(len(P)); r=np.where(u*P>xi,(u*P-xi)/(1-u),0.0); return r
first=True
Ts=[10.**k for k in range(1,9)]
for step in range(400):
    idx=np.nonzero(alive)[0]
    if len(idx)==0: break
    # column phase: columns blocked at xi, explored at P; rows pending with zeta
    R=np.maximum(draw(xi[idx],P[idx],rng),draw(xi[idx],P[idx],rng))
    newQ=np.maximum(Q[idx],R); xi[idx]=P[idx]
    dead=(newQ==zeta[idx]) if not first else np.zeros(len(idx),bool)
    Q[idx]=newQ; smax[idx]=P[idx]+Q[idx]
    alive[idx[dead]]=False; idx=idx[~dead]
    idx=idx[smax[idx]<1e9]
    R=np.maximum(draw(zeta[idx],Q[idx],rng),draw(zeta[idx],Q[idx],rng))
    newP=np.maximum(P[idx],R); zeta[idx]=Q[idx]
    dead=newP==xi[idx]; P[idx]=newP; smax[idx]=P[idx]+Q[idx]; alive[idx[dead]]=False
    big=smax>=1e9; alive[big]=False; first=False
tot=N
for T in Ts:
    p=(smax>=T).sum()/tot; print(f"T=1e{int(np.log10(T))}: P={p:.6f}  P*T^eta={p*T**eta:.4f}  (statistical error {T**eta*np.sqrt(p/tot):.4f})")
ps=[(smax>=T).sum()/tot for T in Ts]
print("local exponents:",[round(-np.log10(ps[i+1]/ps[i]),4) for i in range(len(ps)-1)],"eta",round(eta,4))
