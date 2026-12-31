# Curated by Paata Ivanisvili
# Hostile audit of N129-C: Theorem U. Maximise C(p,E) = ( sup_I|p| / GM_E(p) )^(1/(n-1)) |E|/|I| over sums with n=2,3,4 terms
# (gaps between 0.3/|I| and 60/|I|, zeros real) and E = 1, 2 or 3 intervals in I=[0,1], |E|>=0.12. Theorem U claims C <= 21.
# The mean of log|p| is computed cell by cell with the exact mean of log|p_i+p_i'(t-t_i)| (safe at all zeros).
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def pts(E,N=500):
    L=sum(b-a for a,b in E); t=[];h=[]
    for a,b in E:
        k=max(30,int(N*(b-a)/L)); t.append(a+(b-a)*(np.arange(k)+.5)/k); h.append(np.full(k,(b-a)/k))
    return np.concatenate(t),np.concatenate(h),L
def F(w): 
    w=w.astype(complex); a=np.abs(w); return np.where(a>0,w*np.log(np.where(a>0,w,1))-w,0)
xs=np.linspace(0,1,41)
def val(par,n,t,h,L,full=False):
    gaps=np.exp(np.clip(par[:n-1],np.log(.3),np.log(60))); lam=np.concatenate([[0],np.cumsum(gaps)]); lam-=lam.mean()
    z=np.clip(par[n-1:2*n-2],-.5,1.5); z=np.sort(z)
    if n>2 and np.diff(z).min()<1e-4: return -9
    c=np.linalg.svd(np.exp(1j*np.outer(z,lam)))[2][-1].conj()
    e=np.exp(1j*np.outer(t,lam)); p=e@c; dp=e@(c*1j*lam); dp=np.where(np.abs(dp)<1e-12,1e-12,dp); ze=-p/dp
    m=np.log(np.abs(dp))+(F(h/2-ze)-F(-h/2-ze)).real/h
    s=np.abs(np.exp(1j*np.outer(xs,lam))@c).max()
    return (np.log(s)-(m*h).sum()/L)/(n-1)+np.log(L)
T=float(sys.argv[2]) if len(sys.argv)>2 else 150
if __name__=="__main__":
    for n in (2,3,4):
        t0=time.time(); best=(-9,)
        while time.time()-t0<T/3:
            k=int(rng.integers(1,4)); cut=np.sort(rng.random(2*k)); cut=np.where(rng.random()<.4,cut*.4,cut); E=[(cut[2*i],cut[2*i+1]) for i in range(k)]
            if sum(b-a for a,b in E)<.12 or min(b-a for a,b in E)<.01: continue
            t,h,L=pts(E); x0=np.concatenate([rng.uniform(-1,np.log(50),n-1),rng.choice(t,n-1)])
            r=minimize(lambda q:-val(q,n,t,h,L),x0,method='Nelder-Mead',options=dict(maxiter=500,xatol=1e-4,fatol=1e-6))
            if -r.fun>best[0]:
                t2,h2,_=pts(E,6000); best=(val(r.x,n,t2,h2,L),[(round(a,3),round(b,3)) for a,b in E],np.round(np.exp(r.x[:n-1]),2),np.round(r.x[n-1:],3))
        print("n=",n," largest C = %.4f"%np.exp(best[0]),best[1:],flush=True)
    print("2e =",2*np.e)
