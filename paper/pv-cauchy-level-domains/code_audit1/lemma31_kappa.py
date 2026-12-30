# Curated by Paata Ivanisvili
# Lemma 3.1: kappa(D,z) = -C_r nu(z)/m. The cell D is found from the level curve of U_r; the conformal map f is computed
# independently with Theodorsen's method (fixed point iteration with the conjugation operator), no use of f^{-1} = (y-z)e^{H/m}.
# Second column: the scale-invariant number f''(0)/(2f'(0)) = kappa * f'(0) for a measure with C_r nu(z) -> 2 (not 0): it tends to 0.
import numpy as np
rng=np.random.default_rng(2)
def kappa(w,mk,m,s,n=512):                     # atom of mass m at 0, other charges w,mk; s = size of the cell
    c=lambda y: m*np.log(abs(y))+np.sum(mk*np.log(np.abs(1-y/w)))
    t=c(s*np.exp(0.3j))
    th=2*np.pi*np.arange(n)/n; k=np.fft.fftfreq(n,1/n)
    def rad(a):                                # radius of the level curve in the direction a (Newton in log r)
        x=np.full(a.shape,np.log(s))
        for _ in range(60):
            y=np.exp(x+1j*a); g=m*x+np.sum(mk[:,None]*np.log(np.abs(1-y[None]/w[:,None])),0)-t
            dg=m+np.sum(mk[:,None]*np.real(-(y[None]/w[:,None])/(1-y[None]/w[:,None])),0); x=x-g/dg
        return x
    b=np.zeros(n)
    for _ in range(400): b=np.real(np.fft.ifft(-1j*np.sign(k)*np.fft.fft(rad(th+b)))) ; b-=0
    L=rad(th+b); F=np.fft.fft(L+1j*b)/n        # log(f/zeta) on the circle, b = conjugate of L with mean 0
    a0,a1=F[0],F[1]; f1=np.exp(a0); f2=f1*a1   # f = zeta e^{a0+a1 zeta+...}
    return f2/f1**2, abs(f1)
for _ in range(4):
    w=(1+rng.uniform(0,1,5))*np.exp(2j*np.pi*rng.uniform(0,1,5)); mk=rng.uniform(.1,1,5); m=rng.uniform(.5,2)
    q,_f=kappa(w,mk,m,0.1); print('kappa =',np.round(q,8),'  -C/m =',np.round(np.sum(mk/w)/m,8))
print('atom with C_r nu(z) -> 2, not in equilibrium:')
for s in [0.1,0.03,0.01,0.003]:
    q,f1=kappa(np.array([-1.0+0j]),np.array([2.0]),1.0,s); print('size of cell %.3f: kappa = %.6f, kappa*f\'(0) = %.6f'%(f1,q.real,(q*f1).real))
