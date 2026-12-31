# Curated by Paata Ivanisvili
# find del(p1,p2) (symmetric) with M = kap0+Null(del) >= c0 Pi_0 and (1-2cS)2XM-EM >= 0 (tridiagonal for every l), n = 2
import numpy as np, cvxpy as cp, sys, os
from mpmath import mpf,binomial,factorial
from kappa import tables
def kap0(D):
    fn='/tmp/kap0_%d.npy'%D
    if os.path.exists(fn): return np.load(fn)
    m,q=tables(D,D//2); K=np.zeros((D+1,D//2+1))   # K[l,p]
    for l in range(D+1):
        for p in range((D-l)//2+1): K[l,p]=float(sum(m[l+2*j][p-j]*mpf(2)**(-l-2*j)*binomial(l+2*j,j) for j in range(p+1))*factorial(p)*factorial(p+l))
    np.save(fn,K); return K
def solve(D,cS,c0,solver='CLARABEL',obj='eps',ln=None):
    K=kap0(D); idx={}
    for l in range(D+1):
        for p in range((D-l)//2+1): idx[(l,p)]=len(idx)
    nd=len(idx); de=cp.Variable(nd); eps=cp.Variable(); cons=[]; g=lambda l,p:de[idx[(abs(l),p if l>=0 else p+l)]] if (abs(l),p if l>=0 else p+l) in idx else 0.
    # del as function of (p1,p2), p1=p+l,p2=p ; symmetric
    f=lambda p1,p2: de[idx[(abs(p1-p2),min(p1,p2))]] if min(p1,p2)>=0 and (abs(p1-p2),min(p1,p2)) in idx else 0.
    k0=lambda p1,p2: K[abs(p1-p2),min(p1,p2)] if min(p1,p2)>=0 else 0.
    Md=lambda p1,p2: k0(p1,p2)-(p1+p2+.5)*f(p1,p2) if min(p1,p2)>=0 else 0.
    al=1-2*cS
    for l in range(D+1):
        P=(D-l)//2; dM=[];oM=[];dQ=[];oQ=[]
        for p in range(P+1):
            p1,p2=p+l,p; dM.append(Md(p1,p2)-(c0 if (l==0 and p==0) else 0)); dQ.append(al*(p1*Md(p1-1,p2)+p2*Md(p1,p2-1))-(p1+p2)*Md(p1,p2))
            if p<P: r=np.sqrt((p1+1.)*(p2+1.)); oM.append(r*f(p1,p2)); oQ.append(r*(al*(p1*f(p1-1,p2)+p2*f(p1,p2-1))-(p1+p2+1)*f(p1,p2)))
        for d_,o_,sc in ((dM,oM,0),(dQ,oQ,1)):
            # tridiagonal PSD = sum of 2x2 PSD blocks: d_p = a_p + b_p (+slack), a_p b_{p+1} >= o_p^2
            n_=len(d_); a=cp.Variable(n_,nonneg=True); b=cp.Variable(n_,nonneg=True)
            for p in range(n_):
                w=eps*0 if (sc==1 and l==0 and p==0) else eps*(0.9**(l+2*p))*(1 if sc==0 else 1.)
                cons.append(d_[p]>=a[p]+b[p]+w)
            for p in range(n_-1): cons.append(cp.SOC(a[p]+b[p+1],cp.hstack([2*o_[p],a[p]-b[p+1]])))
    pr=cp.Problem(cp.Maximize(eps),cons+[eps<=1]); pr.solve(solver=solver); return pr.status,eps.value,None if de.value is None else {k:de.value[i] for k,i in idx.items()}
if __name__=='__main__':
    D=int(sys.argv[1])
    for cS in (0.,.05,.1,.15):
        for c0 in (.1,):
            try: r=solve(D,cS,c0); print('D',D,'cS',cS,'c0',c0,r[0],'eps',r[1],flush=True)
            except Exception as ex: print('D',D,cS,c0,'fail',str(ex)[:60])
    if r[2] is None: r=solve(D,0.,.1)
    d=r[2]; np.set_printoptions(precision=4,suppress=True,linewidth=170)
    for l in range(0,min(D,8)+1): print(l,np.array([d[(l,p)] for p in range((D-l)//2+1)]))
