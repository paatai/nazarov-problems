"""Hostile audit A, N062: search for a counterexample to Theorem 1 among polynomials.
Minimise J(f)=int_{|arg f|<eps}|f|dA / int_D|f|dA over f=sum_{k=1}^n a_k z^k (f(0)=0) by L-BFGS on a smoothed
sector indicator (annealed), continuation in the degree, many random starts.  Reported values are recomputed with the
sharp indicator on a finer independent grid."""
import numpy as np, sys, json, time
from scipy.optimize import minimize
from numpy.fft import fft, ifft
def grid(n,Nr,Nt):
    x,w=np.polynomial.legendre.leggauss(Nr); t=(x+1)/2; r=np.sqrt(t); W=w/2*np.pi/Nt   # dA = (1/2)dt dtheta, t=r^2
    return r,W
class Obj:
    def __init__(s,n,eps,Nr=None,Nt=None):
        s.n=n; s.eps=eps; s.Nr=Nr or max(40,int(1.2*n)); s.Nt=Nt or max(256,int(2**np.ceil(np.log2(10*n))))
        s.r,s.W=grid(n,s.Nr,s.Nt); s.P=s.r[:,None]**np.arange(1,n+1)
    def F(s,a):
        c=np.zeros((s.Nr,s.Nt),complex); c[:,1:s.n+1]=s.P*a; return ifft(c,axis=1)*s.Nt
    def val(s,a):
        f=s.F(a); m=abs(f)*s.W[:,None]; return m[abs(np.angle(f))<s.eps].sum()/m.sum()
    def fg(s,x,h):
        a=x[:s.n]+1j*x[s.n:]; f=s.F(a); m=abs(f); th=np.angle(f)
        u=np.clip((s.eps-abs(th))/h,-60,60); ch=1/(1+np.exp(-u)); dch=-ch*(1-ch)/h*np.sign(th)
        W=s.W[:,None]; N=(W*m*ch).sum(); D=(W*m).sum()
        e=np.exp(-1j*th); GN=W*(ch-1j*dch)*e; GD=W*e
        # S_k=sum_i r_i^k sum_m G_im e^{ik theta_m}
        SN=(s.P*(ifft(GN,axis=1)*s.Nt)[:,1:s.n+1]).sum(0); SD=(s.P*(ifft(GD,axis=1)*s.Nt)[:,1:s.n+1]).sum(0)
        g=(SN*D-SD*N)/D**2; return N/D,np.concatenate([g.real,-g.imag])
def optimise(o,a,hs,it=250):
    x=np.concatenate([a.real,a.imag]); x/=np.linalg.norm(x)
    for h in hs:
        res=minimize(o.fg,x,args=(h,),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxcor=20)); x=res.x/np.linalg.norm(res.x)
    return x[:o.n]+1j*x[o.n:]
if __name__=="__main__":
    deg=float(sys.argv[1]); tmax=float(sys.argv[2]); degs=[int(t) for t in sys.argv[3].split(',')]; seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
    eps=np.deg2rad(deg); rng=np.random.default_rng(seed); best={}; t0=time.time(); hs=[eps/3,eps/6,eps/12,eps/25,eps/60]
    prev=None
    for idx,n in enumerate(degs):
        o=Obj(n,eps); of=Obj(n,eps,Nr=3*max(40,int(1.2*n))+7,Nt=4*o.Nt); tn=time.time(); bud=tmax/len(degs); bv=1;ba=None; tr=0
        while time.time()-tn<bud or tr<2:
            if prev is not None and tr%3!=2:
                a=np.zeros(n,complex); a[:len(prev)]=prev; 
                if tr%3==1: a[len(prev):]=0.15*np.abs(prev).max()*(rng.normal(size=n-len(prev))+1j*rng.normal(size=n-len(prev)))*0.3
                if tr>1: a=a*(1+0.2*(rng.normal(size=n)+1j*rng.normal(size=n)))
            else:
                a=(rng.normal(size=n)+1j*rng.normal(size=n))*np.arange(1,n+1)**rng.uniform(-1.5,1.5)
            a=optimise(o,a,hs); v=of.val(a); tr+=1
            if v<bv: bv=v;ba=a
        prev=ba; best[n]=(bv,[[float(z.real),float(z.imag)] for z in ba])
        f=of.F(ba); m=abs(f)*of.W[:,None]; mt=m.sum(); core=m[of.r<0.5].sum()/mt; med=of.r[np.searchsorted(np.cumsum(m.sum(1))/mt,0.5)]
        print("eps=%g deg  n=%3d  min ratio=%.6f (ratio/(eps/pi)=%.3f)  starts=%d  mass in |z|<1/2: %.4f  median radius %.4f  t=%.0fs"%(deg,n,bv,bv/(eps/np.pi),tr,core,med,time.time()-t0),flush=True)
        json.dump(best,open("polymin_%g.json"%deg,"w"))
