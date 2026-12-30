# Curated by Paata Ivanisvili
# Sanity check of Statement 1 on Leja sequences (tau = 1) of discretized compact subsets K of Gamma.
import numpy as np, math
def seg(a,b,n):                                   # points clustered at both ends
    t=0.5*(1-np.cos(np.linspace(0,math.pi,n))); return a+(b-a)*t
sq=[1+1j,-1+1j,-1-1j,1-1j]; n=6000
square=np.concatenate([seg(sq[i],sq[(i+1)%4],n) for i in range(4)])
gap=square[~((abs(square.imag-1)<1e-12)&(abs(square.real)<0.005))]
inner=seg(-0.5+0.2j,0.5+0.2j,n)
diag=np.concatenate([seg(1+1j,-1-1j,n),seg(-1+1j,1-1j,n)])
def cantor(a,b,k):
    I=[(a,b)]
    for _ in range(k): I=[J for (p,q) in I for J in ((p,p+(q-p)/3),(q-(q-p)/3,q))]
    return np.array([p for J in I for p in J])
sets={'square with gap + inner segment':np.concatenate([gap,inner]),'square + diagonals (loops)':np.concatenate([square,diag]),
      'square with gap + Cantor set':np.concatenate([gap,cantor(-0.5+0.2j,0.5+0.2j,11)]),'cross':diag,
      'inner segment + one side':np.concatenate([inner,seg(sq[0],sq[1],n)])}
Nmax=1600
for name,K in sets.items():
    for start in (0,len(K)-1):
        x=[K[start]]; W=np.log(np.abs(K-x[0])+1e-300); mx=[0.0,W.max()]
        for k in range(1,Nmax+1):
            i=int(np.argmax(W)); x.append(K[i]); W=W+np.log(np.abs(K-K[i])+1e-300); mx.append(W.max())
        x=np.array(x); out=[]
        for N in (50,200,800,1600):
            A=np.abs(x[:N+1,None]-x[None,:N+1]); np.fill_diagonal(A,9); d=min(A.min(),.5); LA=np.log(A)
            D=[mx[N]-mx[j]-LA[j,j+1:N].sum() for j in range(N)]
            out.append(f'N={N}: maxD={max(D):6.2f} log(1/d)={math.log(1/d):5.2f} ratio={max(D)/math.log(1/d):5.2f}')
        print(f'{name:32s}',' | '.join(out))
