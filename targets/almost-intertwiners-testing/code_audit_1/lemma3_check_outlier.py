# Curated by Paata Ivanisvili
# Is the ratio 3.17 of lemmas123.py (seed 2, r=2, cluster) real? Recompute Lemma 3 with 60-digit arithmetic
# on random cluster measures with full-rank atoms at well separated and at close positions.
import mpmath as mp, numpy as np, sys
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); r=2
def sym(M):
    N=(M+M.H)/2
    for a in range(N.rows):
        N[a,a]=N[a,a].real
        for b in range(a): N[b,a]=mp.conj(N[a,b])
    return N
def eigmax(M): 
    E=mp.eighe(sym(M),eigvals_only=True); return max(E)
def run(n,depth,mode):
    if mode==0: t=[mp.mpf(float(x)) for x in rng.random(n)]
    else: t=[(mp.mpf(1)/10+mp.mpf(float(x))**6/2)%1 for x in rng.random(n)]
    S=[]
    for k in range(n):
        A=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)); A=A @ A.conj().T
        v=rng.normal(size=r)+1j*rng.normal(size=r); A=(np.outer(v,v.conj())+10.0**(-rng.integers(0,6))*A)*np.exp(2*rng.normal())
        A=mp.matrix(A.tolist()); S.append(sym(A))
    I=mp.eye(r)
    V=[]
    for x in t:
        z=mp.expjpi(-2*x); W=mp.matrix(r,2*r)
        for a in range(r): W[a,a]=1; W[a,a+r]=z
        V.append(W)
    H=[V[k].H*S[k]*V[k] for k in range(n)]
    nodes={}
    for j in range(depth+1):
        for k in range(n): nodes.setdefault((j,int(mp.floor(t[k]*2**j))),[]).append(k)
    eps=mp.mpf(10)**(-40); Id=mp.eye(2*r)
    tr=sum(H[k][a,a].real for k in range(n) for a in range(2*r))
    sig={P:sum((H[k] for k in ks),mp.zeros(2*r)) for P,ks in nodes.items()}
    par=lambda P:(P[0]-1,P[1]//2); m={};Y={}
    for P in sorted(nodes):
        m[P]=sig[P]+(m[par(P)]/4 if P[0]>0 else eps*tr*Id)
        Y[P]=Id-m[P]**-1*sig[P]
    ch={P:[Q for Q in nodes if Q[0]==P[0]+1 and Q[1]//2==P[1]] for P in nodes}
    Lam={}
    for P in nodes:
        v=mp.matrix((rng.normal(size=2*r)+1j*rng.normal(size=2*r)).tolist()); v=sig[P]*v
        nv=mp.sqrt(sum(abs(x)**2 for x in v)); v=v/nv
        Lam[P]=(v*v.H)*mp.mpf(float(np.exp(2*rng.normal())*(rng.random()<.7)))*sig[P][0,0].real
    LL={};B=mp.mpf(0)
    for P in sorted(nodes,reverse=True):
        In=Lam[P]
        for C in ch[P]: In=In+LL[C]
        LL[P]=Y[P].H*In*Y[P]
        L=mp.cholesky(sym(sig[P]+eps*tr*Id)); Li=L**-1; B=max(B,eigmax(Li*LL[P]*Li.H))
    # quadratic form in phi: use phi supported on atoms, phi_k arbitrary: L^2 norm matrix = diag(S_k)
    N=n*r; E=mp.zeros(N); g={}
    for P in sorted(nodes):
        G=mp.zeros(2*r,N)
        for k in nodes[P]:
            X=V[k].H*S[k]
            for a in range(2*r):
                for b in range(r): G[a,k*r+b]=X[a,b]
        rhs=G+(m[par(P)]*g[par(P)]/4 if P[0]>0 else mp.zeros(2*r,N)); g[P]=m[P]**-1*rhs
        y=(sig[P]+eps*tr*Id)**-1*G-g[P]; E=E+y.H*Lam[P]*y
    D=mp.zeros(N)
    for k in range(n):
        Lk=mp.cholesky(S[k]); Lki=Lk**-1
        for a in range(r):
            for b in range(r): D[k*r+a,k*r+b]=Lki[a,b]
    return eigmax(D*E*D.H)/B
best=0
for it in range(int(sys.argv[2])):
    n=int(rng.integers(3,7)); v=run(n,int(rng.integers(4,9)),it%2); best=max(best,v)
print('seed',sys.argv[1],'max ratio Lemma 3 (60 digits):',mp.nstr(best,6))
