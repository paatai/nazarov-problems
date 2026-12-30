# Curated by Paata Ivanisvili
# numerics for n >= 2, m = 2, index i = 1: one scale-separated step for V = alpha A + beta C (vectors), beta = 2 sqrt2-(1+sqrt2) alpha,
# A = grad int P_tau(u_tau f) dtau/sqrt tau, C = int P_tau((grad u_tau) f) dtau/sqrt tau (multipliers k/sqrt(k^2+k2^2), k2/sqrt(k^2+k2^2)). Is E|(f^2,h+V)|^q >= |(1,h)|^q ?
import numpy as np, sys, itertools
from scipy.optimize import minimize
n=int(sys.argv[1]); N=int(sys.argv[2]); q=float(sys.argv[3]); K2=int(sys.argv[4]); trials=int(sys.argv[5]); rng=np.random.default_rng(int(sys.argv[6])); al=float(sys.argv[7]); be=2*np.sqrt(2)-(1+np.sqrt(2))*al
k1=np.fft.fftfreq(N,1/N); KK=np.meshgrid(*[k1]*n,indexing='ij'); k2=sum(k*k for k in KK); KD=[np.where(np.abs(k)==N//2,0,k) for k in KK]; ax=tuple(range(1,n+1))
z,w=np.polynomial.legendre.leggauss(30); a0,a1=np.log(3e-3/N*8),np.log(7.); s=np.exp(a0+(z+1)/2*(a1-a0)); ws=(w/2*(a1-a0)*s*2/np.sqrt(np.pi)).reshape((-1,)+(1,)*n); E=np.exp(-s.reshape((-1,)+(1,)*n)**2*k2)
X=np.meshgrid(*[np.arange(N)/N]*n,indexing='ij'); ph=[]; R=range(-int(K2**.5),int(K2**.5)+1)
for kv in itertools.product(R,repeat=n):
    if kv>(0,)*n and sum(c*c for c in kv)<=K2: t=2*np.pi*sum(c*x for c,x in zip(kv,X)); ph+=[np.cos(t).ravel(),np.sin(t).ravel()]
Phi=np.array(ph); D=len(Phi)
def fields(f):
    F=np.fft.fftn(f); U=np.real(np.fft.ifftn(E*F,axes=ax)); P=np.fft.fftn((U*f-1.),axes=ax); G=(ws*E*P).sum(0); A=[np.real(np.fft.ifftn(1j*k*G)) for k in KD]
    C=[]
    for k in KD: dU=np.real(np.fft.ifftn(1j*k*E*F,axes=ax)); C.append(np.real(np.fft.ifftn((ws*E*np.fft.fftn(dU*f,axes=ax)).sum(0))))
    return A,C
def J(v,full=False):
    th=v[:D] @ Phi; h=v[D:]; f=np.exp(th-th.max()); f=(f/f.mean()).reshape((N,)*n); A,C=fields(f); r2=f**4+sum((al*a+be*c+t)**2 for a,c,t in zip(A,C,h)); h2=1+h @ h
    val=(r2**(q/2)).mean()-h2**(q/2) if q>0 else .5*np.log(r2).mean()-.5*np.log(h2); nr=((np.sqrt(f)-1)**2).mean()+1e-6; r=val*h2**((2-q)/2)/nr
    return (r,nr,np.linalg.norm(h),f.min(),f.max()) if full else r
for tr in range(trials):
    v=np.concatenate([rng.normal(size=D)*rng.choice([.2,.5,1.]),rng.normal(size=n)*rng.choice([0,.3,1.5])]); r=minimize(J,v,method='L-BFGS-B',options=dict(maxiter=35)); print('trial',tr,np.round(J(r.x,True),4),flush=True)
