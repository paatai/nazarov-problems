# Curated by Paata Ivanisvili
# Search (heuristic numerics) for a periodic profile f>=0, mean 1, with F[f] <= kappa (f^2-1) everywhere and F[f] >= -kappa(f^2+1), n=1, m=2.
import numpy as np, sys
from scipy.optimize import minimize
N=int(sys.argv[2]) if len(sys.argv)>2 else 64
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
# quadrature of G=int_0^inf u_s^2 ds by sum over s nodes; F=i sum (k+l)/sqrt(k^2+l^2): use 1/sqrt(k^2+l^2)=c int exp(-s^2(k^2+l^2)) ds, c=2/sqrt(pi)
k=np.fft.fftfreq(N,1.0/N)
z,w=np.polynomial.legendre.leggauss(60); ls=np.log(1e-3/N*8)+(z+1)/2*(np.log(8.0)-np.log(1e-3/N*8)); s=np.exp(ls); ws=w/2*(np.log(8.0)-np.log(1e-3/N*8))*s*2/np.sqrt(np.pi)
E=np.exp(-np.outer(s**2,k**2))      # (S,N)
kd=k.copy(); 
if N%2==0: kd[N//2]=0
def field(f):
    fh=np.fft.fft(f)/N
    U=np.real(np.fft.ifft(E*fh[None,:],axis=1))*N  # u_s(x)
    Q=(U**2-1.0)                      # subtract mean density part (constant)
    Gh=np.fft.fft((ws[:,None]*Q).sum(0))/N
    return np.real(np.fft.ifft(1j*kd*Gh))*N
def field_grad(f,lam): # gradient of sum lam*F
    fh=np.fft.fft(f)/N
    U=np.real(np.fft.ifft(E*fh[None,:],axis=1))*N
    # F = D(sum ws U^2), adjoint: D^T lam = -D lam
    dl=np.real(np.fft.ifft(-1j*kd*np.fft.fft(lam)))
    R=2*ws[:,None]*U*dl[None,:]
    Rh=np.fft.fft(R,axis=1)
    return np.real(np.fft.ifft((E*Rh).sum(0)))
if __name__=="__main__":
    # test: linearization = 2 * (i sgn k)
    x=np.arange(N)/N; g=1e-4*np.cos(2*np.pi*3*x); print('lin check',np.max(np.abs(field(1+g)-(-2e-4*np.sin(2*np.pi*3*x))))/1e-4)
    f=1+0.3*rng.normal(size=N); lam=rng.normal(size=N); f/=f.mean(); e=1e-5*rng.normal(size=N)
    print('grad check',(lam @ (field(f+e)-field(f-e)))/2, field_grad(f,lam) @ e)
