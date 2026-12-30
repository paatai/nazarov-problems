# Curated by Paata Ivanisvili
# numerics: is d/dt int log|grad w(.,t)| dx <= 0 at every height t (torus of side 2 pi, dimension n, w = int u^m e^{-t^2/4tau} dtau/sqrt tau)? also with |grad w|^q.
import numpy as np, sys, itertools
from scipy.optimize import minimize
n=int(sys.argv[1]); N=int(sys.argv[2]); m=int(sys.argv[3]); q=float(sys.argv[4]); kmax=int(sys.argv[5]); K2=int(sys.argv[9]) if len(sys.argv)>9 else kmax**2; trials=int(sys.argv[6]); rng=np.random.default_rng(int(sys.argv[7])); ts=[float(z) for z in sys.argv[8].split(',')]
k1=np.fft.fftfreq(N,1/N); KK=np.meshgrid(*[k1]*n,indexing='ij'); k2=sum(k*k for k in KK); KD=[np.where(np.abs(k)==N//2,0,k) for k in KK]; ax=tuple(range(1,n+1))
X=np.meshgrid(*[np.arange(N)/N]*n,indexing='ij'); ph=[]
for kv in itertools.product(range(-kmax,kmax+1),repeat=n):
    if kv>(0,)*n and sum(c*c for c in kv)<=K2: t=2*np.pi*sum(c*x for c,x in zip(kv,X)); ph+=[np.cos(t).ravel(),np.sin(t).ravel()]
Phi=np.array(ph); D=len(Phi)
z,wq=np.polynomial.legendre.leggauss(40)
def setup(t):
    a0,a1=np.log(t*t/60),np.log(60.); tau=np.exp(a0+(z+1)/2*(a1-a0)); dt=wq/2*(a1-a0)*tau; g=np.exp(-t*t/4/tau)/np.sqrt(tau)*dt; sh=(-1,)+(1,)*n
    # constants (k=0 part) handled by subtracting mean^m; s-part added analytically: int (t/2tau) g = sqrt(pi) for u=1
    return np.exp(-tau.reshape(sh)*k2),g.reshape(sh),(g*t/2/tau).reshape(sh),tau
def rate(v,t,S,full=False):
    E,g,gs,tau=S; th=v[:D] @ Phi; h=v[D:]; f=np.exp(th-th.max()); f=f/f.mean(); F=np.fft.fftn(f.reshape((N,)*n)); U=np.real(np.fft.ifftn(E*F,axes=ax)); w0=((U**m-1)*g).sum(0); s=np.sqrt(np.pi)+((U**m-1)*gs).sum(0)
    wh=np.fft.fftn(w0); V=[-np.real(np.fft.ifftn(1j*k*wh))+a for k,a in zip(KD,h)]; Lw=np.real(np.fft.ifftn(-k2*wh)); sh=np.fft.fftn(s); ds=[np.real(np.fft.ifftn(1j*k*sh)) for k in KD]
    dU2=sum(np.real(np.fft.ifftn(1j*k*E*F,axes=ax))**2 for k in KD); de=m*(m-1)*(U**(m-2)*dU2*g).sum(0); wtt=de-Lw; r2=s*s+sum(a*a for a in V)
    # d/dt log|F| = (s s_t+V.V_t)/|F|^2, s_t=-w_tt, V_t=grad s
    val=-((r2**(q/2-1))*(-s*wtt+sum(a*b for a,b in zip(V,ds)))).mean()*t; nr=((np.log(s)-np.log(s).mean())**2).mean()+1e-9
    return (val/nr,val,nr,s.min(),s.max()) if full else val/nr
for t in ts:
    S=setup(t); best=None
    for tr in range(trials):
        v=np.concatenate([rng.normal(size=D)*rng.choice([.2,.6,1.5]),rng.normal(size=n)*rng.choice([0,1.,3.])]); r=minimize(rate,v,args=(t,S),method='L-BFGS-B',options=dict(maxiter=40)); R=rate(r.x,t,S,True)
        if best is None or R[0]<best[0]: best=R+(np.linalg.norm(r.x[D:]),)
    print('t',t,'min of -t L\'(t)/var(log s):',np.round(best,5),flush=True)
