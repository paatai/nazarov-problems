# Curated by Paata Ivanisvili
# own test of Section 10 of blind_reconstruction_C.md (N049): identity (10.2), junctions (C2)-(C4), rays (C5), as an abstract linear model.
import numpy as np, itertools
rng=np.random.default_rng(5)
K=4; ch=[1,2,3,2,2]            # number of children at each level; D_{n_0}={Q_0}
ncell=int(np.prod(ch))         # finest cells = the cubes P, all of volume 1
def cubes(j):                  # cubes of D_{n_j} as index ranges
    m=int(np.prod(ch[:j+1])); w=ncell//m; return [np.arange(a*w,(a+1)*w) for a in range(m)]
D={j:cubes(j) for j in range(0,K+1)}
T={}
for i in range(1,K+1):         # T_0^{(i)} acts inside the cubes of D_{n_{i-1}}; not symmetric
    M=np.zeros((ncell,ncell))
    for R in D[i-1]: M[np.ix_(R,R)]=rng.normal(size=(len(R),len(R)))
    T[i]=M
T[K+1]=np.zeros((ncell,ncell))
b1={};b2={}
for k in range(1,K+1):
    f=np.zeros(ncell);g=np.zeros(ncell)
    for R in D[k]:
        u=rng.normal(size=len(R)); f[R]=u-u.mean()+1; u=rng.normal(size=len(R)); g[R]=u-u.mean()+1
    b1[k]=f;b2[k]=g            # b_R^i on every R of level k
types=[(k,t) for k in range(1,K+1) for t in ((0,1) if k<K else (0,))]
def act(M,f,k):                # sum over R in D_{n_k} of M(f 1_R) (needed for i<=k only)
    return M@f
al={};alp={}
for (k,t) in types:
    al[k,t]=sum((T[i]@b1[k] for i in range(k+t+1,K+1)),np.zeros(ncell)); alp[k,t]=sum((T[i].T@b2[k] for i in range(k+t+1,K+1)),np.zeros(ncell))
FP=lambda ka,kb:al[ka]*b2[kb[0]]-b1[ka[0]]*alp[kb]     # one number for each P (cell volume 1)
err=0;rays={}
for j in range(1,K+1):
    KK=[ka for ka in types if ka[0]<=j]
    for Rn,R in enumerate(D[j]):
        n=len(R); av=lambda x:x[R].mean()
        y={};yp={}
        X={1:[(j,0),(j,1)],2:[(j,1)],3:[(j,1)]}
        for v in (1,2,3): y[v]={ka:0. for ka in KK}; yp[v]={ka:0. for ka in KK}
        for ka in KK:
            k,t=ka
            if k<j:
                y[1][ka]=av(b2[j]*sum((T[i]@b1[k] for i in range(k+t+1,j+1)),np.zeros(ncell))); yp[1][ka]=av(b1[j]*sum((T[i].T@b2[k] for i in range(k+t+1,j+1)),np.zeros(ncell)))
                y[2][ka]=av(b2[j]*(T[j+1]@b1[k])); yp[2][ka]=av(b1[j]*(T[j+1].T@b2[k]))
        z=av(b2[j]*(T[j+1]@b1[j])); y[3][(j,0)]=z; yp[3][(j,0)]=z
        F={v:{(ka,kb):y[v][ka]*(kb in X[v])-(ka in X[v])*yp[v][kb] for ka in KK for kb in KK} for v in (1,2,3)}
        for ka in KK:
            for kb in KK:
                lhs=FP(ka,kb)[R].sum() if max(ka[0],kb[0])==j else 0.
                err=max(err,abs(lhs-n*sum(F[v][ka,kb] for v in (1,2,3))))
        rays[j,Rn]=(y,yp,X,F)
print('max defect of (10.2):',err)
# junction (C4): -|R|F^v(ka,kb)+|R| y_ka [kb in X] = |R| [ka in X] y'_kb
e4=max(abs(-F[v][ka,kb]+y[v][ka]*(kb in X[v])-(ka in X[v])*yp[v][kb]) for (y,yp,X,F) in rays.values() for v in (1,2,3) for (ka,kb) in F[v])
# junction (C2): sum_j F_P^{(j)} = F_P and -a h'+F_P=-g a''
e2=max(np.abs(-al[ka]*b2[kb[0]]+FP(ka,kb)+b1[ka[0]]*alp[kb]).max() for ka in types for kb in types)
print('junctions (C2),(C4):',e2,e4)
# ray (C5) on balls 0..M; coordinates: coefficients with respect to v_B (range) and psi'_2 (range); pairings <e1,v'>=1,<e2,psi2>=1, others 0
def ray(M,c1,c2):              # b = sum c1_i e_1 + c2_i e_2 ; returns coefficients of v_{B_i} and psi'_2^{B_i} in T b (|R|=1)
    V=np.zeros(M+1);Ps=np.zeros(M+1)
    for i in range(0,M-1):
        s=c2[i+2]; V[i]-=s
        if i<=M-3: V[i+1]+=s
        p=-c1[i]+(c1[i+1] if i<=M-3 else 0.); Ps[i+2]+=p
    return V,Ps
ok=True
for M in range(2,12):
    V,Ps=ray(M,np.zeros(M+1),np.ones(M+1)); w=np.zeros(M+1); w[0]=-1; ok&=np.allclose(V,w) and np.allclose(Ps,0)
    for m in range(0,M-1):
        c=np.zeros(M+1); c[:m+1]=1; V,Ps=ray(M,c,np.zeros(M+1)); w=np.zeros(M+1); w[m+2]=-1; ok&=np.allclose(V,0) and np.allclose(Ps,w)
print('rays (C5) correct:',ok)
# geometry (10.5): random axis-parallel cubes that contain B_0; the ball two steps after the last full ball is outside
bad=0
for _ in range(20000):
    d=int(rng.integers(3,6)); rho=1.; c0=rng.uniform(0,1,d); s=rng.uniform(4,300); lo=c0-rho-rng.uniform(0,s-2*rho,d); hi=lo+s
    i=0
    while np.all(c0+4*rho*(i+1)+rho<=hi): i+=1
    c=c0+4*rho*(i+2)
    if np.all(np.maximum(lo-c,0)+np.maximum(c-hi,0)<rho): 
        gap=np.linalg.norm(np.maximum(lo-c,0)+np.maximum(c-hi,0)); bad+=gap<rho
print('violations of (10.5):',bad)
