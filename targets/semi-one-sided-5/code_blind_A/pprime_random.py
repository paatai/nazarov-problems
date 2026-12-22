# Curated by Paata Ivanisvili
# Section 8.4: random search (Nelder-Mead, up to 4 atoms) for violations of (P') and of Conjecture X for K = {k}, k <= 14.
import numpy as np, sys
from scipy.optimize import minimize
def ser(th,m,k):
    q=np.arange(1,k); h=2*(np.exp(-1j*np.outer(q,th))@m); d=np.zeros(k,complex); d[0]=1
    for j in range(1,k): d[j]=-np.sum(q[:j]*h[:j]*d[j-1::-1][:j])/j
    return d
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def quant(x,r,k):
    th=np.concatenate([[0],x[:r-1]]); w=np.exp(x[r-1:2*r-1]-np.max(x[r-1:2*r-1])); w/=w.sum(); M=np.exp(x[2*r-1])
    d=ser(th,M*w,k+1); S=np.sum(abs(d[:k])**2); j=np.arange(k)
    Q=np.exp(1j*np.outer(th,j))@((1-j/k)*d[:k]); P1=np.sum(w*abs(Q)**2)/S
    X=abs(d[k])**2/(4*M*M*S); return P1,X,th,w,M
for k in (2,3,4,5,6,8,10,14):
    for idx in (0,1):
        b=(-9,)
        for t in range(60):
            r=int(rng.integers(1,5)); x0=np.concatenate([rng.uniform(0,2*np.pi,r-1),rng.normal(0,1,r),[rng.uniform(-2,5)]])
            f=lambda x:-quant(x,r,k)[idx] if -5<x[-1]<7 and np.ptp(x[r-1:2*r-1])<12 else 0
            try: o=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1500,xatol=1e-9,fatol=1e-12))
            except Exception: continue
            if -o.fun>b[0]: b=(-o.fun,r,o.x)
        P1,X,th,w,M=quant(b[2],b[1],k)
        print('k=%d %s max=%.6f  (P1=%.4f X=%.4f) M=%.4g th/pi=%s w=%s'%(k,"(P')" if idx==0 else 'X|K|=1',b[0],P1,X,M,(th/np.pi%2).round(3),w.round(3)),flush=True)
