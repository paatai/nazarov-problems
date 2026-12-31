# Curated by Paata Ivanisvili
# Prop. 7.8 with even integer eigenvalues (optional change O1): walk on the cycle, d = 4 sqrt(beta); eigenvalues changed to even integers, eigenfunctions kept; test rates, product rule, parity
import numpy as np, math
from fractions import Fraction as Fr
beta,M=2.0,24; x=np.array(list(range(1,M+1))+[-k for k in range(1,M+1)]); n=2*M; pi=beta**abs(x).astype(float); ix={int(v):i for i,v in enumerate(x)}
W=np.zeros((n,n))
for k in range(1,M):
    for s in (1,-1): i,j=ix[s*k],ix[s*(k+1)]; W[i,j]=W[j,i]=beta**(k+1)
i,j=ix[1],ix[-1]; W[i,j]=W[j,i]=beta/2; i,j=ix[M],ix[-M]; W[i,j]=W[j,i]=beta**(M+1)/2
s=np.sqrt(pi); S=np.diag(W.sum(1)/pi)-W/np.outer(s,s); lam,V=np.linalg.eigh(S)
eps=1e-2; q=10**10; lam2=np.array([0]+[round((l+eps)*q)/q for l in lam[1:]]); I=np.array([round(l*2*q) for l in lam2]); assert len(set(I.tolist()))==n
S2=V @ np.diag(I/(2*q)) @ V.T; off=S2-np.diag(np.diag(S2)); print('largest off-diagonal entry of the new generator (must be < 0):',off.max()-0*np.eye(n)[0,1] if off[~np.eye(n,dtype=bool)].max()<0 else off[~np.eye(n,dtype=bool)].max())
print('off-diagonal max',off[~np.eye(n,dtype=bool)].max(),' all eigenvalues even integers:',all(v%2==0 for v in I))
d=4*beta**.5*2*q; F=[k for k in range(1,n) if I[k]>d*(1+1e-3)]; bad=0; cnt=0
for a in F:
    for b in F:
        prod=(V[:,a]/s)*(V[:,b]/s)*s; c=V.T @ prod
        for k in range(n):
            if abs(c[k])>1e-12:
                cnt+=1; j=I[k]
                ok=(abs(I[a]-I[b])<=j<=I[a]+I[b]) and (j!=0 or I[a]==I[b]) and (I[a]+I[b]-j)%2==0
                bad+= not ok
print('components',len(F),'coefficients',cnt,'violations of the rule or of the parity:',bad)
