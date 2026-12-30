# Curated by Paata Ivanisvili
import numpy as np
exec(open('/tmp/work/checkA.py').read().split('worst=1')[0])
# arbitrary sequence of points on unit circle: g=0, M_m computed on fine grid (values enter only algebraically)
rng=np.random.default_rng(3); N=14; x=np.exp(2j*np.pi*rng.random(N+1)); grid=np.exp(2j*np.pi*np.arange(20000)/20000)
M=[0.0]
for m in range(1,N+1): M.append(np.max(np.sum(np.log(np.abs(grid[:,None]-x[:m])),axis=1)))
h=lambda m,z: M[m]-np.sum(np.log(np.abs(z-x[:m])))
d=np.abs(x[:,None]-x[None,:]); np.fill_diagonal(d,9); e=d.min(axis=1)/22
D=lambda l: M[N]-M[l]-np.sum(np.log(np.abs(x[l]-x[l+1:N])))-np.log(e[l]) if l<N else 0.0
err=0
for l in range(N):
    S=x[l+1:]; p,c=sol(S,e[l+1:],x[l]); lam=-np.log(e[l])+p @ np.log(np.abs(S-x[l]))+c
    rhs=lam-(N-l)*c+sum(p[i-l-1]*(D(i)+h(i,x[i])-h(l,x[i])) for i in range(l+1,N+1)); err=max(err,abs(D(l)-rhs))
j,t=3,11; err2=abs(h(j,x[t])+M[t]-M[j]-np.sum(np.log(np.abs(x[j]-x[j+1:t])))-np.log(abs(x[j]-x[t]))-h(t,x[t])-np.sum(np.log(np.abs(x[t]-x[j+1:t])/np.abs(x[j]-x[j+1:t]))))
print('chain identity error',err,'pair identity error',err2)
