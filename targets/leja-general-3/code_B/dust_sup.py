# Curated by Paata Ivanisvili
# is the Naim kernel j(z,w) of the four-corner Cantor set bounded above and below for z, w in different clusters of generation 0 when the level m grows?
import numpy as np, time
from dust_check import cantor
for q in (0.2,0.25,0.33):
    for c0 in (0.04,0.3) if q==0.2 else (0.04,):
        for m in (2,3,4,5,6):
            t=time.time(); P,l=cantor(q,m); n=len(P); D=np.abs(P[:,None]-P[None,:]); eps=c0*(D+9*np.eye(n)).min(); M=np.log(D+eps*np.eye(n)); del D
            Mi=np.linalg.inv(M); del M; w=Mi.sum(axis=1); W=w.sum(); mu=w/W; lab=np.arange(n)%4; a=np.where(lab==0)[0]; b=np.where(lab==1)[0]; d=np.where(lab==3)[0]
            if mu.min()<=0: print('ratio %.2f c0 %.2f m=%d: mu not positive'%(q,c0,m)); continue
            ja=2*np.pi*(Mi[np.ix_(a,b)]-np.outer(w[a],w[b])/W)/np.outer(mu[a],mu[b]); jd=2*np.pi*(Mi[np.ix_(a,d)]-np.outer(w[a],w[d])/W)/np.outer(mu[a],mu[d])
            avg=(mu[a] @ ja @ mu[b])/(mu[a].sum()*mu[b].sum())
            print('ratio %.2f c0 %.2f m=%d n=%d: adjacent clusters j in [%.2f, %.2f], mean %.2f ; diagonal clusters [%.2f, %.2f] ; min/max of n*mu %.3f %.3f (%.0f s)'%(q,c0,m,n,ja.min(),ja.max(),avg,jd.min(),jd.max(),n*mu.min(),n*mu.max(),time.time()-t),flush=True)
