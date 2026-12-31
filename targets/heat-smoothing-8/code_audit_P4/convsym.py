# Curated by Paata Ivanisvili
# symmetric K0 = sum c_k e_k on (supp w)^n via types; ratio D/G' for large n
import numpy as np, sys, itertools
from math import lgamma
from scipy.optimize import minimize
from multiprocessing import Pool
def types(n,m):
    if m==1: return np.array([[n]])
    return np.vstack([np.hstack([np.full((len(t),1),k),t]) for k in range(n+1) for t in [types(n-k,m-1)]])
class Sym:
    def __init__(s,n,pts,w,dw):
        T=types(n,len(pts)); s.n=n; lg=np.array([lgamma(k+1) for k in range(n+1)])
        s.W=np.exp(lg[n]-lg[T].sum(1)+T @ np.log(w)); ph=-dw/w; s.ph1=T @ ph; s.ph2=T @ ph**2
        P=np.zeros((len(T),n+1),complex); P[:,0]=1
        for i,p in enumerate(pts):
            cnt=T[:,i].copy()
            for _ in range(n):
                on=cnt>0
                if not on.any(): break
                P[on,1:]=P[on,1:]+p*P[on,:-1]; cnt[on]-=1
        s.A=P*np.exp(-.5*(lg[n]-lg-lg[::-1])); s.T=T; s.pts=pts
    def val(s,c,r):
        K=s.A@c; a=np.abs(K); M=a.max(); a=a/M+1e-150; K=K/M; m=s.W*a**(r-2); sq=np.sqrt(m); F=.5*s.ph1*K
        B=sq[:,None]*s.A; nb=np.linalg.norm(B,axis=0); y=sq*F; sol=np.linalg.lstsq(B/nb,y,rcond=1e-13)[0]; d2=(np.abs(y-(B/nb)@sol)**2).sum()
        ar=s.W*a**r; N=ar.sum(); S=.25*(ar*s.ph2).sum(); G=-(ar*s.ph1).sum(); return (d2-S)/N,G/N
    def prod(s,a): lg=np.array([lgamma(k+1) for k in range(s.n+1)]); return np.exp(.5*(lg[-1]-lg-lg[::-1]))*np.array([a**k for k in range(s.n+1)],complex)
def meas(kind,R,e):
    if kind=='two': pts=np.array([1,-1,R,-R],complex); q=np.array([.5,.5])
    if kind=='four': pts=np.array([1,-1,R,-R,1j*R,-1j*R],complex); q=np.full(4,.25)
    if kind=='tri3': pts=np.r_[1,-1,R*np.exp(2j*np.pi*np.arange(3)/3)]; q=np.full(3,1/3)
    return pts,np.r_[(1-e)/2,(1-e)/2,e*q],np.r_[-.5,-.5,q]
def job(a):
    n,kind,R,e,r,opt=a; M=Sym(n,*meas(kind,R,e)); rng=np.random.default_rng(3); best=(-9e9,None,None)
    def f(z): D,G=M.val(z[:n+1]+1j*z[n+1:],r); return -D/max(G,1e-10*n)
    cand=[]
    for t in range(600):
        u=t%6
        if u==0: c=M.prod(rng.normal()*rng.choice([.1,.5,1,2]))+rng.normal()*rng.choice([.01,.1,1,10])*M.prod(rng.normal()*rng.choice([.1,.5,1,2]))
        elif u==1: c=M.prod((rng.normal()+1j*rng.normal())*.5)+rng.normal()*M.prod((rng.normal()+1j*rng.normal())*.5)
        elif u==2: c=np.zeros(n+1,complex); k=rng.integers(n+1); l=rng.integers(n+1); c[k]=1; c[l]+=rng.normal()+1j*rng.normal()*(t%4==2)
        elif u==3: c=np.zeros(n+1,complex); c[rng.integers(n+1)]=1; c=c+.3*rng.normal(size=n+1)
        elif u==4: b=rng.normal(); c=M.prod(b)+rng.choice([1,-1])*M.prod(-b)
        else: c=rng.normal(size=n+1)+1j*rng.normal(size=n+1)*(t%4==1)
        z=np.r_[c.real,c.imag]; z=z/np.abs(z).max(); cand.append((f(z),t,z))
    cand.sort(key=lambda x:x[0])
    for v,t,z in cand[:opt]:
        o=minimize(f,z,method='BFGS',options=dict(maxiter=80)); v2=min(v,o.fun)
        if -v2>best[0]: best=(-v2,t%6,-v)
    return a,best
if __name__=="__main__":
    ns=[int(x) for x in sys.argv[1].split(',')]; kinds=sys.argv[2].split(',')
    jobs=[(n,k,1.8 if k=='two' else 1.5,e,r,4) for k in kinds for r in (1.2,1.5,1.9) for e in (.01,.1,.4) for n in ns]
    with Pool(8) as P:
        for a,b in P.imap(job,jobs,chunksize=1): print("%s r=%.1f e=%.2f n=%2d: max D/G' found %.4f (start family %d: %.4f)"%(a[1],a[4],a[3],a[0],b[0],b[1],b[2]),flush=True)
