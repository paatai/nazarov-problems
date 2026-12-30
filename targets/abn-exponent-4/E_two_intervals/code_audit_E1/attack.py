# Curated by Paata Ivanisvili
# adversarial search: S (|S|=1, up to J components) for which the criteria (A), (B), (N) of Section 9 ALL fail, exact heights. V > 0 would refute the scheme of Section 9.
import numpy as np, sys, time
from heights import martin
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def HN(q,k):
    x=np.linspace(0,np.pi/2-1e-9,40001); rho=np.sqrt((q+k)/(1+k)); return min(.5,(((1-np.cos(x))/2+q*np.cos(x)/2)/((2/np.pi)*np.arctan(rho*np.tan(np.pi/4+x/2)))).min())
def crit(L,g,q,k,n,hn,full=False):
    a=0;G=[]
    for i,l in enumerate(L): G.append((a,a+l)); a+=l+(g[i] if i<len(g) else 0)
    try: h=martin(G,200)[1]
    except np.linalg.LinAlgError: return -9.
    if not np.all(np.isfinite(h)) or h.max()>.5002: return -9.
    m=h.max(); d=1-2*m; B=1+k; J=len(L); H=B*m
    for i in range(J):
        for j in range(i,J):
            I=G[j][1]-G[i][0]; out=np.concatenate([h[:i],h[j+1:]]); H=min(H,I*n+B*(out.max() if len(out) else 0))
    v=min((k/(1+k)-d)/(k/(1+k)),(H-(q+(1-q)*d))/n,(H-hn)/n)
    return (v,d,H,h) if full else v
def dec(z,J): l=np.exp(np.clip(z[:J],-25,3)); return l/l.sum(),np.exp(np.clip(z[J:],-14,3))
t0=time.time(); worst=(-9,)
for k in (1e-3,.01,.03,.05,.08,.12,.2,.245):
    for tau in (.02,.1,.3,.5,1,2,5,20,100):
        q=tau*k
        if q>.5: continue
        Y=(2/np.pi)*(.5+k)*np.log(1/np.tan(np.pi*k/(2+4*k)))
        if Y<=.5+2*q: continue                                      # Theorem 2 applies
        n=martin([(0,1-q),(1-q+k,1+k)],1500)[1][1]; hn=HN(q,k); best=(-9,None)
        for J in (2,3,4):
            for tr in range(6):
                z=np.zeros(2*J-1); main=rng.integers(J); z[:J]=np.log(n*10**rng.uniform(-1.5,.7,J)); z[main]=0; z[J:]=np.log(10**rng.uniform(-1.3,.5,J-1))
                f=lambda z: -crit(*dec(z,J),q,k,n,hn); r=minimize(f,z,method='Nelder-Mead',options=dict(maxiter=220,xatol=1e-4,fatol=1e-6))
                if -r.fun>best[0]: best=(-r.fun,dec(r.x,J))
        print('k %.4g tau %.3g q %.3g  n/q %.3f  HN/n %.3f  (HN-q)/(n) %.3f   max V %.4f  J=%d'%(k,tau,q,n/q,hn/n,(hn-q)/n,best[0],len(best[1][0])),flush=True)
        if best[0]>worst[0]: worst=(best[0],k,tau,best[1])
print('largest V over all (must be < 0):',worst[:3],worst[3],'time %.0f s'%(time.time()-t0))
