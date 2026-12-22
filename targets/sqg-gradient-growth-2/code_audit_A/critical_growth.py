"""Evidence only: growth of sup|grad theta| for the critical equation, sup norm of the data ~ M,
data M (sin x1 sin x2 + N^-1 sin(N x2)); computed as Theta_s + v.grad Theta + M^-1 Lambda Theta = 0."""
import sys, numpy as np
from numpy.fft import rfft2, irfft2
n = int(sys.argv[1]); smax = float(sys.argv[2])
x = 2*np.pi*np.arange(n)/n; X1, X2 = np.meshgrid(x, x, indexing='ij')
k1 = np.fft.fftfreq(n, 1/n)[:,None]; k2 = np.arange(n//2+1)[None,:]
lam = np.sqrt(k1**2+k2**2); il = np.zeros_like(lam); il[lam>0] = 1/lam[lam>0]
mask = ((np.abs(k1) < n/3) & (np.abs(k2) < n/3)).astype(float)
def nl(h):
    psi = h*il
    v1 = irfft2(1j*k2*psi, s=(n,n)); v2 = irfft2(-1j*k1*psi, s=(n,n))
    return -mask*rfft2(v1*irfft2(1j*k1*h, s=(n,n))+v2*irfft2(1j*k2*h, s=(n,n)))
def sup(h): return np.hypot(irfft2(1j*k1*h, s=(n,n)), irfft2(1j*k2*h, s=(n,n))).max()
for spec in sys.argv[3:]:
    M, N = [int(a) for a in spec.split(':')]
    h = rfft2(np.sin(X1)*np.sin(X2)+np.sin(N*X2)/N); g0 = sup(h); best = g0; sb = 0
    dt = 0.02; E = np.exp(-lam*dt/2/M); s = 0; j = 0
    while s < smax:   # integrating factor RK4
        a = nl(h); b = nl(E*(h+dt/2*a)); c = nl(E*h+dt/2*b); d = nl(E*E*h+dt*E*c)
        h = E*E*h+dt/6*(E*E*a+2*E*(b+c)+d); s += dt; j += 1
        if j % 5 == 0:
            g = sup(h)
            if g > best: best, sb = g, s
    tail = np.sqrt((np.abs(h[(lam > 0.8*n/3)])**2).sum())/np.sqrt((np.abs(h)**2).sum())
    print(f"M={M:4d} N={N} ratio={best/g0:7.3f} at s={sb:.2f}  passive prediction M/(2 sqrt2 e N)={M/(2*2**.5*np.e*N):7.2f} tail={tail:.1e}", flush=True)
