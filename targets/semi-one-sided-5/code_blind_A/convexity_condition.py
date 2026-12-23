# Curated by Paata Ivanisvili
# Section 8.4, condition (P''): sum_{i<=k} int |delta_{<i}|^2 dmubar <= k S_k, equivalently Sigma' := d/dM sum_{i<=k} S_i >= -2 J, J = sum_{j<k} j |d_j|^2.
# Random search (Nelder-Mead, up to 4 atoms, M between 0.0025 and 1100) for the minimum of (Sigma' + 2J)/J.
import numpy as np, sys
from scipy.optimize import minimize
def ser(th,m,k):
    q=np.arange(1,k); h=2*(np.exp(-1j*np.outer(q,th))@m); d=np.zeros(k,complex); d[0]=1
    for j in range(1,k): d[j]=-np.sum(q[:j]*h[:j]*d[j-1::-1][:j])/j
    return d
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def gap(x,r,k):
    th=np.concatenate([[0],x[:r-1]]); w=np.exp(x[r-1:2*r-1]-np.max(x[r-1:2*r-1])); w/=w.sum(); M=np.exp(x[2*r-1])
    d=ser(th,M*w,k); q=np.arange(1,k); m=np.exp(-1j*np.outer(q,th))@w
    # Re<G P_i,P_i> = Re sum_{q>=1} m_q conj(r_q(i)), r_q(i)=sum_{j<i-q} conj(d_j) d_{j+q}... compute dS_i/dM = -4 Re <G P_i,P_i>
    tot=0
    for i in range(1,k+1):
        P=d[:i]; s=0
        for qq in range(1,i): s+=m[qq-1]*np.sum(P[:i-qq]*np.conj(P[qq:]))
        tot+=-4*s.real
    J=np.sum(np.arange(k)*abs(d)**2)
    return (tot+2*J)/J if J>1e-300 else 9.0, th, w, M
for k in (3,4,5,6,8,10):
    b=(1e9,)
    for t in range(80):
        r=int(rng.integers(1,5)); x0=np.concatenate([rng.uniform(0,2*np.pi,r-1),rng.normal(0,1,r),[rng.uniform(-3,5)]])
        f=lambda x: gap(x,r,k)[0] if -6<x[-1]<7 and np.ptp(x[r-1:2*r-1])<12 else 9.0
        try: o=minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=1200,xatol=1e-9,fatol=1e-12))
        except Exception: continue
        if o.fun<b[0]: b=(o.fun,r,o.x)
    g,th,w,M=gap(b[2],b[1],k)
    print("k=%d min (Sigma'+2J)/J = %.5f  M=%.4g th/pi=%s w=%s"%(k,g,M,(th/np.pi%2).round(3),w.round(3)),flush=True)
