# Curated by Paata Ivanisvili
# Audit 1: C*(Q) = lim r from equation (1.8) (piecewise linear r, exact logs), and the bounds of Theorem 1.3(a).
import numpy as np
from math import log, exp
def cstar(Q, J=60, per=60):
    k=1-1/Q; mj=[Q*(1-k**j) for j in range(J+2)]
    M=[0.0]; r=[0.0]
    M=list(np.linspace(0,1,per+1)); r=[0.0]*(per+1)
    for j in range(1,J+1):
        new=np.linspace(mj[j],mj[j+1],per+1)[1:]
        for x in new:
            m=(x-1)/k; Ms=np.array(M); rs=np.array(r)
            i=np.searchsorted(Ms,m); i=min(max(i,1),len(Ms)-1); rm=rs[i-1]+(rs[i]-rs[i-1])*(m-Ms[i-1])/(Ms[i]-Ms[i-1])
            X=np.append(Ms[:i],m); Y=np.append(rs[:i],rm); dX=np.diff(X); dY=np.diff(Y)
            def P(R):
                a=R-Y[:-1]; b=R-Y[1:]; d=a-b
                with np.errstate(divide='ignore',invalid='ignore'): t=np.where(d>1e-12*a,np.log(a/b)/np.where(d==0,1,d),1/a)
                return (dX*t).sum()
            lo=rm; hi=rm+2*m*50+10
            for _ in range(80):
                c=(lo+hi)/2
                if P(c)>0.5: lo=c
                else: hi=c
            M.append(x); r.append(hi)
    return r[-1], M, r
def upper(Q):
    k=1-1/Q; best=1e9
    for a in np.linspace(1.05,30,4000):
        n=np.arange(1,4000); s=(k**n/(n-1/a)).sum()
        if s<=a: best=min(best,2*Q*a*a/(a-1))
    return best
for Q in (1.5,2,5):
    J=int(log(1e-7)/log(1-1/Q))+1
    c,M,r=cstar(Q,J=J,per=40)
    print(Q,'C* ~ %.4f'%c,' lower %.4f'%(2*Q*log(1/(1-exp(-1/Q)))),' upper %.4f'%upper(Q))
