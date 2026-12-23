# Curated by Paata Ivanisvili
"""Floating point tests of (G) for polytopes that are orbits of Weyl/Coxeter groups, and their polars (Monte Carlo; a = Rr is replaced by 1 in the right side)."""
# (G) for polytopes P_i={x: <w om_i,x> <= 1} and their polars, Weyl groups E6(+-1), E7, H3, F4, E8, H4; Monte Carlo with invariants of degree 6, 8, 10
import numpy as np

from math import comb
rng=np.random.default_rng(5)
def gram(kind):
    n={'E6':6,'E7':7,'E8':8,'F4':4,'H3':3,'H4':4}[kind]; G=2*np.eye(n)
    def e(i,j,m=3): G[i,j]=G[j,i]=-2*np.cos(np.pi/m)
    if kind[0]=='E':
        for i in range(n-2): e(i,i+1)
        e(2,n-1)
    if kind=='F4': e(0,1); e(1,2,4); e(2,3)
    if kind=='H3': e(0,1,5); e(1,2)
    if kind=='H4': e(0,1,5); e(1,2); e(2,3)
    return G
def dimH(n,k): return comb(n+k-1,k)-comb(n+k-3,k-2)
def lam(n,k):
    r=1.
    for i in range(k//2): r*=(2*i+1)/(n-1+2*i)
    return (-1)**(k//2)*r
def gegP(n,K,t):
    P=[np.ones_like(t),t]
    for k in range(1,K): P.append(((2*k+n-2)*t*P[k]-k*P[k-1])/(k+n-2))
    return P
def run(kind,N=60000):
    G=gram(kind); n=len(G); C=np.linalg.cholesky(G)     # rows = simple roots, norm^2 2
    Om=np.linalg.inv(C).T                                # rows om_i with <om_i,al_j>=delta
    X=rng.standard_normal((N,n)); X/=np.linalg.norm(X,axis=1)[:,None]
    U=X.copy()
    for it in range(4000):
        ch=False
        for i in range(n):
            s=U@C[i]; m=s<-1e-12
            if m.any(): U[m]-=np.outer(s[m],C[i]); ch=True
        if not ch: break
    if kind=='E6':   # add -1: use the pair (U, dominant rep of -X)
        V=-X
        for it in range(4000):
            ch=False
            for i in range(n):
                s=V@C[i]; m=s<-1e-12
                if m.any(): V[m]-=np.outer(s[m],C[i]); ch=True
            if not ch: break
    # roots orbit for invariants: reflections orbit of a simple root
    S=[C[0]]; seen={tuple(np.round(C[0],6))}
    k=0
    while k<len(S):
        for i in range(n):
            v=S[k]-(S[k]@C[i])*C[i]; t=tuple(np.round(v,6))
            if t not in seen: seen.add(t); S.append(v)
        k+=1
    S=np.array(S)/np.sqrt(2)
    Q={}
    acc={k:0 for k in (4,6,8,10,12)}
    for a in range(0,len(S),40):
        P=gegP(n,12,X@S[a:a+40].T)
        for k in acc: acc[k]=acc[k]+P[k].sum(1)
    for k in acc:
        s2=(acc[k]**2).mean(); Q[k]=acc[k]/np.sqrt(s2) if s2>1e-6*len(S)**2/dimH(n,k)*len(S)/len(S) else None
    print(kind,"n=%d roots %d"%(n,len(S)))
    IP=U@Om.T
    if kind=='E6': IP2=V@Om.T
    M=Om@Om.T
    for i in range(n):
        g=IP[:,i]; hP=(IP/M[i]).max(1)
        if kind=='E6': g=np.maximum(g,IP2[:,i]); hP=None
        for name in ("P","polar"):
            if hP is None:
                if name=="P": continue
                continue
            rho,h=(1/g,hP) if name=="P" else (1/hP,g)
            r=rho**(n-1); r=r/r.mean(); rk={k:((r*Q[k]).mean()**2 if Q[k] is not None else 0.) for k in Q}
            L=-sum(k*(k+n-2)*lam(n,k)*rk[k] for k in rk); R=(n-1)*(r*(1-rho/h)).mean()
            print("  %s orbit %d: max/min rho %.3f; r_4^2 %.4f r_6^2=%.4f r_8^2=%.4f r_10^2=%.4f  L=%.3f R=%.3f ratio %.3f"%(name,i,rho.max()/rho.min(),rk[4],rk[6],rk[8],rk[10],L,R,L/R))
for kind in ("H3","F4","H4","E7","E8"): run(kind,60000 if kind!="E8" else 30000)
