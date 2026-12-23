"""Hostile audit A, N062: self-similar competitors with infinitely many separated scales at one boundary point.
On the upper half-plane take G(w)=w^{-2} h(log w), h(zeta)=sum_k c_k exp(2 pi i k zeta/T), 0<Im zeta<pi, so that h(zeta+T)=h(zeta).
Then |G|dA=|h| dxi deta (zeta=xi+i eta) is invariant under w -> e^T w: every scale carries the same mass, the total mass diverges
logarithmically, so after truncation (exponent 2-, transplanted to the disc, value at 0 subtracted) the ratio of Theorem 1 tends to
   R(h)=int_cell |h| 1{arg(e^{-2 i eta}h) in sector of half-opening eps} / int_cell |h| .
Hence inf_h R(h) >= delta(eps): these are test functions with unboundedly many generations.  Theorem 1 predicts inf_h R(h)>0.
(The multiplier must be 1.  If h(zeta+T)=e^{2 pi i s}h(zeta), one cell is not representative: the sector has to be averaged over the
rotations by 2 pi s j.  For s=1/2 this is the case s=0 with period 2T; for irrational s the average is eps/pi.  So only s=0 is run.)
We minimise R over the coefficients c_k, |k|<=K, for several T (L-BFGS on a smoothed indicator, values recomputed with the
sharp indicator on a finer grid)."""
import numpy as np, sys, time
from scipy.optimize import minimize
from numpy.fft import ifft
class Cell:
    def __init__(o,K,T,s,eps,Ne=None,Nx=None):
        o.K=K;o.T=T;o.s=s;o.eps=eps; o.Nx=Nx or max(64,int(2**np.ceil(np.log2(12*K+8)))); o.Ne=Ne or max(40,int(16+5*np.pi*K/T))
        # nodes in eta graded towards 0 and pi: eta=pi*t^2(3-2t)
        x,w=np.polynomial.legendre.leggauss(o.Ne); t=(x+1)/2; o.eta=np.pi*t*t*(3-2*t); o.W=w/2*np.pi*6*t*(1-t)/o.Nx
        k=np.arange(-K,K+1); o.k=k; o.P=np.exp(-2*np.pi*(k+s)*(o.eta[:,None]-np.pi/2)/T-abs(k+s)*np.pi**2/T)   # each mode has sup 1
        o.ph=np.exp(-2j*o.eta)[:,None]; o.xi=np.exp(2j*np.pi*s*np.arange(o.Nx)/o.Nx)[None,:]
    def H(o,c):
        A=np.zeros((o.Ne,o.Nx),complex); A[:,o.k%o.Nx]=o.P*c; return ifft(A,axis=1)*o.Nx*o.xi*o.ph
    def val(o,c):
        h=o.H(c); m=abs(h)*o.W[:,None]; return m[abs(np.angle(h))<o.eps].sum()/m.sum()
    def fg(o,x,hh):
        n=len(o.k); c=x[:n]+1j*x[n:]; h=o.H(c); m=abs(h); th=np.angle(h)
        u=np.clip((o.eps-abs(th))/hh,-60,60); ch=1/(1+np.exp(-u)); dch=-ch*(1-ch)/hh*np.sign(th); W=o.W[:,None]
        N=(W*m*ch).sum(); D=(W*m).sum(); e=np.exp(-1j*th)*W*o.ph*o.xi
        S=lambda G:(o.P*(ifft(G,axis=1)*o.Nx)[:,o.k%o.Nx]).sum(0)
        g=(S((ch-1j*dch)*e)*D-S(e)*N)/D**2; return N/D,np.concatenate([g.real,-g.imag])
def opt(o,c,hs,it=120):
    x=np.concatenate([c.real,c.imag]); x/=np.linalg.norm(x)
    for h in hs: x=minimize(o.fg,x,args=(h,),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxcor=20)).x; x/=np.linalg.norm(x)
    n=len(o.k); return x[:n]+1j*x[n:]
if __name__=="__main__":
    deg=float(sys.argv[1]); bud=float(sys.argv[2]); eps=np.deg2rad(deg); rng=np.random.default_rng(7); hs=[eps/3,eps/6,eps/12,eps/25,eps/60]
    o=Cell(3,2.0,0.3,eps); x=rng.normal(size=14); v,g=o.fg(x,0.1)      # gradient test
    print("gradient test",max(abs((o.fg(x+d,.1)[0]-o.fg(x-d,.1)[0])/2e-6-g[i]) for i,d in enumerate(1e-6*np.eye(14))),flush=True)
    c=np.zeros(7,complex); c[3]=1; print("h=const, s=0:",Cell(3,2.0,0,eps,Ne=400).val(c)/(eps/np.pi),"(expected 1)",flush=True)
    for T in (2.0,4.0,8.0):
        for s in (0.0,):
            prev=None; res=[]
            for K in (1,2,4,8,16,32):
                o=Cell(K,T,s,eps); of=Cell(K,T,s,eps,Ne=max(200,3*o.Ne+1),Nx=4*o.Nx); bv=9; t0=time.time(); tr=0
                while time.time()-t0<bud or tr<2:
                    n=2*K+1; c=np.zeros(n,complex)
                    if prev is not None and tr%3!=2:
                        d=(n-len(prev))//2; c[d:n-d]=prev; amp=0.0 if tr==0 else 0.2
                        c+=amp*abs(prev).max()*(rng.normal(size=n)+1j*rng.normal(size=n))*rng.random()
                    else: c=rng.normal(size=n)+1j*rng.normal(size=n)
                    c=opt(o,c,hs); v=of.val(c); tr+=1
                    if v<bv: bv=v; bc=c
                prev=bc; res.append(bv/(eps/np.pi))
            print("eps=%g deg T=%.1f  R/(eps/pi) for K=1,2,4,8,16,32: "%(deg,T)+" ".join("%.4f"%v for v in res),flush=True)
