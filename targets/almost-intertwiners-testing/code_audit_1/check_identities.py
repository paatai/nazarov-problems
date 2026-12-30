# Curated by Paata Ivanisvili
# Second pass: numerical check of (7.2), of the claim L_S[z] = sum ||a_QQ y_Q||^2 (5.13), of (6.3) and of the two
# hypotheses used in Proposition 7, with the true operator T_rho, random matrix measures and two random grids.
# B[Q] is replaced by the full projection onto functions of L^2(w) on Q that are orthogonal to 1_Q(e0+xi e1) and live on children
# (the identities hold for arbitrary operators B[Q]).
import numpy as np
from lemmas123 import measure, psd_pow
rng=np.random.default_rng(5); worst=0
for trial in range(40):
    r=int(rng.integers(1,4)); n=int(rng.integers(3,9)); depth=int(rng.integers(3,7)); rho=.97
    t,S=measure(['random','cluster'][trial%2],n,r,depth); tw=rng.random(6); z=np.exp(2j*np.pi*t); x=np.exp(2j*np.pi*tw)
    V=[np.hstack([np.eye(r),np.conj(zz)*np.eye(r)]) for zz in z]; H=[V[k].conj().T @ S[k] @ V[k] for k in range(n)]
    A=np.stack([S[k] @ V[k] for k in range(n)])          # dsigma p_c at atom k = A[k] c
    def T(ks): return np.concatenate([sum((A[k]/(x[j]-rho*z[k]) for k in ks),np.zeros((r,2*r),complex)) for j in range(6)])
    nodes={}
    for j in range(depth+1):
        for k in range(n): nodes.setdefault((j,int(t[k]*2**j)),[]).append(k)
    par=lambda P:(P[0]-1,P[1]//2)
    def anc(P):
        out=[P]
        while out[-1][0]>0: out.append(par(out[-1]))
        return out
    B={Q:rng.normal(size=(3,6*r))+1j*rng.normal(size=(3,6*r)) for Q in nodes}
    sig={P:sum(H[k] for k in ks) for P,ks in nodes.items()}; eps=1e-9*np.trace(sig[(0,0)]).real*np.eye(2*r)
    m={}
    for P in sorted(nodes): m[P]=sig[P]+(m[par(P)]/4 if P[0] else eps)
    a=lambda P,Q:B[Q] @ T([k for k in nodes[P] if P==Q or k not in nodes[anc(Q)[anc(Q).index(P)-1]]])
    b=lambda S_,Q:B[Q] @ T(nodes[S_])
    # phi supported on P0, arbitrary; P0 a random node
    P0=list(nodes)[rng.integers(len(nodes))]; phi={k:rng.normal(size=r)+1j*rng.normal(size=r) for k in nodes[P0]}
    const=trial%4==0; cz=rng.normal(size=2*r)+1j*rng.normal(size=2*r)
    if const: phi={k:V[k] @ cz for k in nodes[P0]}
    sub=[P for P in sorted(nodes) if P0 in anc(P)]; g={};d={};y={};f={}
    for P in sub:
        rhs=sum(V[k].conj().T @ S[k] @ phi[k] for k in nodes[P]); f[P]=cz if const else np.linalg.pinv(sig[P],1e-9) @ rhs
        gp=g[par(P)] if P!=P0 else np.zeros(2*r,complex)
        g[P]=np.linalg.solve(m[P],rhs+(m[par(P)] @ gp/4 if P!=P0 else 0)); d[P]=g[P]-gp; y[P]=f[P]-g[P]
    for Q in sub:
        ch=[P for P in anc(Q) if P0 in anc(P)]
        full=sum(a(P,Q) @ f[P] for P in ch)
        e=lambda S_:sum((a(P,Q) for P in ch if P[0]<S_[0]),np.zeros((3,2*r),complex))
        rhs=b(P0,Q) @ g[Q]-sum((e(S_) @ d[S_] for S_ in ch if S_!=P0),np.zeros(3,complex))+sum((a(P,Q) @ y[P] for P in ch if P!=Q),np.zeros(3,complex))+a(Q,Q) @ y[Q]
        worst=max(worst,np.abs(full-rhs).max()/(1+np.abs(full).max()))
        if const:
            Y=lambda P:np.eye(2*r)-np.linalg.solve(m[P],sig[P]); v=cz.copy()
            for P in ch[::-1]: v=Y(P) @ v
            worst=max(worst,np.abs(a(Q,Q) @ (v-y[Q])).max()/(1+np.abs(full).max()), np.abs(full-b(P0,Q) @ cz).max()/(1+np.abs(full).max()))
print('largest relative error in (7.2)+(7.1), (5.13) and full sum = b_{P0,Q}z : %.2e'%worst)
