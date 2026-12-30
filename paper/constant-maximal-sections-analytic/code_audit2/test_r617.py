# Curated by Paata Ivanisvili
# Remark 6.17: h_K = 1 + sum_j binom(1/n,j) eps^j y^(3j)/(1-3j), y = <v,e>: P_K must be constant = omega_n and M_K not constant. Also with w = y^3 - 2 y^5 in place of y^3 (h - y h' = (1+eps w)^(1/n)).
import numpy as np
from math import pi,gamma
from bodies import *
rng=np.random.default_rng(3)
for d,m in ((3,80),(4,30),(5,16)):
    n=d-1; X,W=sphere(n,m); om=pi**(n/2)/gamma(n/2+1)
    for name,w in (('y^3',{3:1.}),('y^3-2y^5',{3:1.,5:-2.})):
        eps=.05; JJ=12; deg=5*JJ; wp=np.zeros(deg+1); wp[0]=1; pi_=np.zeros(deg+1); pi_[0]=1; bn=1.; ww=np.zeros(deg+1)
        for k,c in w.items(): ww[k]=c
        for j in range(1,JJ+1):
            bn*=(1./n-j+1)/j; wp=np.convolve(wp,ww)[:deg+1]; pi_+=bn*eps**j*wp
        coef={k:pi_[k]/(1-k) for k in range(2,deg+1) if abs(pi_[k])>1e-18}; assert abs(pi_[1])<1e-15
        P=[];M=[]
        for _ in range(5):
            Qm=np.linalg.qr(rng.normal(size=(d,d)))[0]; e=np.zeros(d);e[0]=1; a=(Qm.T @ e).astype(complex)
            K=Body([(c,a,k) for k,c in coef.items()],real=False); p,b=projection(K,X,W); P.append(p.real); M.append(critical(K,X,W,(W*b).sum()/W.sum())[0].real)
        print('d=%d w=%-9s P_K/omega_n-1 for 5 directions: max %.1e;  M_K/omega_n-1 between %.6f and %.6f'%(d,name,max(abs(np.array(P)/om-1)),min(M)/om-1,max(M)/om-1),flush=True)
