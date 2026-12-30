# Curated by Paata Ivanisvili
# repair of the s=13 row: rescale x so that rho has its maximum exactly at t=1, M = ceil(1/p), density factor theta = 1/(M p) <= 1; also search the author's intervals
import numpy as np, math
from scipy.optimize import minimize_scalar, brentq
from s14_own import *
s=13; F=np.load(V+'F_s13.npy'); z0=Ex(s,[0,.24,.67,2.3],F)
r=minimize_scalar(lambda t:-z0.Ef(t),bounds=(.9,1.15),method='bounded',options=dict(xatol=1e-13)); ts=r.x; E=[0]+[x/np.sqrt(ts) for x in (.24,.67,2.3)]
z=Ex(s,E,F); e=z.Ef(1.); grid=np.exp(np.linspace(np.log(1e-4),np.log(1e5),40001)); R=np.array([z.Ef(t) for t in grid])/e; far=np.abs(np.log(grid))>.05
M=math.ceil(1/(32*e)); print('t*=%.8f, new intervals %s, max rho-1 = %.2e, max of rho outside |log t|<0.05: %.8f, 1/p=%.3f -> M=%d, theta=%.7f, d=%d'%(ts,[round(x,6) for x in E[1:]],R.max()-1,R[far].max(),1/(32*e),M,1/(32*e*M),13*M))
np.save('E13.npy',np.array(E[1:]))
# author's intervals: one-parameter family of solutions of Ef=.1*2^-13, E|x|^2=13; look for 2-3 decimals
lm=np.log(z.mult); n=z.n.astype(float)
def st(E):
    E=np.concatenate([[0],E,[np.inf]]); q=np.diff(Phi(E)); u=np.where(np.isfinite(E),E,0); m2=(q-np.diff(u*ph(u)))/q; w=np.exp(lm+n @ np.log(q))*F; return w.sum()*2**s/.1-1,(w*(n @ m2)).sum()/w.sum()-s
from scipy.optimize import fsolve
hits=[]
for k in range(100,401):
    a=k/1000
    for g in ((.66,2.3),(.75,2.75),(.8,2.2),(.6,2.4)):
        x,info,ok,_=fsolve(lambda y:st([a,y[0],y[1]]),g,full_output=True)
        if ok==1 and .4<x[0]<1.1 and 1.5<x[1]<3.2: hits.append((max(abs(x[0]*1000-round(x[0]*1000)),abs(x[1]*1000-round(x[1]*1000))),a,round(x[0],5),round(x[1],5)))
hits=sorted(set(hits)); print('closest three-decimal intervals:',hits[:4])
