# Curated by Paata Ivanisvili
import numpy as np
exec(open('/tmp/work/checkB.py').read().split("j,t=3,11")[0])
# circle: cap=1, log cap=0. chain from infinity
n=N+1; k=-np.log(np.abs(x[:,None]-x[None,:])+np.diag(e)); A=np.zeros((n+1,n+1)); A[:n,:n]=k; A[:n,n]=1; A[n,:n]=1
sol0=np.linalg.solve(A,np.append(np.zeros(n),1)); nu=sol0[:n].copy(); I=lambda v: v @ k @ v
tot=0; hterm=0; V0=I(nu); maxerr=0
prevlaw=[] ; hterm=sum(nu[l]*h(l,x[l]) for l in range(n))
for l in range(N):
    p,c=sol(x[l+1:],e[l+1:],x[l]); lam=-np.log(e[l])+p @ np.log(np.abs(x[l+1:]-x[l]))+c; pl=nu[l]
    maxerr=max(maxerr,abs(pl-c/lam)); tot+=lam*pl-(N-l)*lam*pl**2
    hterm+=pl*sum(p[i-l-1]*(h(i,x[i])-h(l,x[i])) for i in range(l+1,n))
    nn=nu.copy(); nn[l]=0; nn[l+1:]+=pl*p; maxerr=max(maxerr,abs(I(nn)-I(nu)-lam*pl**2)); nu=nn
print('energy errors',maxerr,' norm identity error',abs(M[N]-(tot-N*V0+hterm)))
