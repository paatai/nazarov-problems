# Curated by Paata Ivanisvili
import numpy as np, sys
from gap2 import kern
from scipy.interpolate import CubicSpline
def table(k,N,T,ng=20001):
    e=1e-7; c0=0.5*e*(kern(e,k,N)[0]-kern(-e,k,N)[0]); J=int(45/T)+2
    z=np.linspace(-T/2,T/2,ng); z[ng//2]=1e-9; r=np.zeros(ng)
    for j in range(-J,J+1): r+=kern(z+j*T,k,N)
    r-=c0*np.pi/T/np.tan(np.pi*z/T); return c0,z,r
def run(k,N,T,M=160,steps=6000,seed=0):
    c0,z,r=table(k,N,T); rng=np.random.default_rng(seed); t=np.sort((np.arange(M)+0.3*rng.standard_normal(M)*M/40)/M*T%T)
    def force(t):
        D=t[:,None]-t[None]; D=(D+T/2)%T-T/2; np.fill_diagonal(D,1.0); F=c0*np.pi/T/np.tan(np.pi*D/T)+np.interp(D,z,r); np.fill_diagonal(F,0); return F.sum(1)/M
    dt=0.2/(c0*np.pi*M/T/M*M/ M *M) if False else 0.15*(T/M)**2*M/(c0*2)
    for it in range(steps):
        F=force(t); t=t+dt*np.clip(F-F.mean(),-0.3*T/M/dt,0.3*T/M/dt); 
        if it%50==0: t=np.sort(t%T)
    F=force(t); g=np.diff(np.r_[t,t[0]+T]); return c0,F.mean(),F.std(),g.max()/T,t,F,dt*steps
if __name__=="__main__":
    k=int(sys.argv[1]);N=int(sys.argv[2])
    for T in [float(x) for x in sys.argv[3:]]:
        c0,c,sd,gap,t,F,tt=run(k,N,T); print('k=%d N=%d T=%.2f c0=%.4f drift c=%+.5f sd=%.5f biggest gap/T=%.3f time=%.1f'%(k,N,T,c0,c,sd,gap,tt),flush=True)
