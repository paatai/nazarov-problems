# Curated by Paata Ivanisvili
# Paper audit 1 of N121: a search for counterexamples to Theorem 1 among bodies of revolution with piecewise linear profile f (d = 3,...,9).
# Q = |b-o| * 2 d gamma_d / ((d-2) w(K)); Theorem 1 says Q < 1 for d >= 8; thin cones give Q -> 1.
import numpy as np, math
from scipy.special import gamma
from scipy.optimize import minimize
rng=np.random.default_rng(2)
ph=(np.arange(1200)+.5)*math.pi/1200; CP,SP=np.cos(ph),np.sin(ph)
xg,wg=np.polynomial.legendre.leggauss(12)
def Q(x,d,full=False):
    k=len(x)//2; ts=np.r_[0,np.cumsum(np.abs(x[:k-1])+1e-9)]; ts=ts/ts[-1]; fs=np.abs(x[k:2*k])
    # concave hull of the profile points and of (t,0)
    P=sorted([(t,f) for t,f in zip(ts,fs)]+[(0,0),(1,0)]); H=[]
    for p in P:
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=np.array(H); 
    S=0;B=0
    for (t0,f0),(t1,f1) in zip(H[:-1],H[1:]):
        L=math.hypot(t1-t0,f1-f0)
        if L==0: continue
        u=(xg+1)/2; f=f0+(f1-f0)*u; t=t0+(t1-t0)*u; ww=wg/2*L*f**(d-2); S+=ww.sum(); B+=(ww*t).sum()
    if S<=0: return 0
    b=B/S; g=gamma(d/2)/(math.sqrt(math.pi)*gamma((d+1)/2))
    os=np.linspace(0,1,801); r2=((H[:,0][:,None]-os)**2+H[:,1][:,None]**2).max(0); i=r2.argmin(); o=os[i]
    lo,hi=max(0,o-1/800),min(1,o+1/800); os=np.linspace(lo,hi,401); r2=((H[:,0][:,None]-os)**2+H[:,1][:,None]**2).max(0); o=os[r2.argmin()]
    h=(H[:,0][:,None]*CP+H[:,1][:,None]*SP).max(0); wgt=SP**(d-2); w=2*(h*wgt).sum()/wgt.sum()
    return -abs(b-o)*2*d*g/((d-2)*w)
for d in (3,4,5,6,7,8,9):
    best=0; thick=0
    for tr in range(40):
        k=rng.integers(2,6); x0=np.r_[rng.random(k-1)+.05,rng.random(k)*rng.choice([.05,.2,.6,1.])]
        r=minimize(Q,x0,args=(d,),method='Nelder-Mead',options=dict(maxiter=900,xatol=1e-5,fatol=1e-9))
        if r.fun<best: best=r.fun; bx=r.x
    print("d=%d: largest Q found %.5f, profile radii %s"%(d,-best,np.round(np.abs(bx[len(bx)//2:]),4)),flush=True)
