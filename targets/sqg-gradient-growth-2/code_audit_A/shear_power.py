"""Auditor's Appendix B: Theta(0) = sin x2 + N^-1 cos(N x1), viscosity eps.  2 pi/N-periodic in x1, so use X = N x1.
Compares the solution with the leading term
   exp(-eps s) sin z + N^-1 Re[ E(z,s) exp(iN(x1-b)) ],  b = tau(s) cos z, m = sqrt(1+tau^2 sin^2 z),
   E = exp( int_0^s ( i exp(-eps s') cos z / m - eps N m ) ds' ).
v = (d2 Lambda^-1, -d1 Lambda^-1) Theta.  Arguments: N n1 n2 smax epsfactor  (eps = epsfactor/N)."""
import sys, numpy as np
from numpy.fft import rfft2, irfft2
N, n1, n2 = [int(a) for a in sys.argv[1:4]]; smax = float(sys.argv[4]); eps = float(sys.argv[5])/N
X = 2*np.pi*np.arange(n1)/n1; z = 2*np.pi*np.arange(n2)/n2
# axis 0 = X (full fft), axis 1 = z (rfft)
j = np.fft.fftfreq(n1, 1/n1)[:, None]; k = np.arange(n2//2+1)[None, :]
lam = np.sqrt(N**2*j**2+k**2); il = np.zeros_like(lam); il[lam > 0] = 1/lam[lam > 0]
mask = ((np.abs(j) < n1/3) & (k < n2/3)).astype(float); d1 = 1j*N*j; d2 = 1j*k; sh = (n1, n2)
def nl(h):
    p = h*il
    return -mask*rfft2(irfft2(d2*p, s=sh)*irfft2(d1*h, s=sh)-irfft2(d1*p, s=sh)*irfft2(d2*h, s=sh))
XX, ZZ = np.meshgrid(X, z, indexing='ij'); h = rfft2(np.sin(ZZ)+np.cos(XX)/N)
jm = n1/3; dt = 0.8*2.8/(N*jm*1.2); st = int(np.ceil(1/dt)); dt = 1/st; Q = np.exp(-eps*lam*dt/2)
ph = np.zeros(n2); da = np.zeros(n2); tau = 0.0; s = 0.0
def f(s_): t = (1-np.exp(-eps*s_))/eps if eps > 0 else s_; m = np.sqrt(1+(t*np.sin(z))**2); return np.exp(-eps*s_)*np.cos(z)/m, eps*N*m, t
print(f"N={N} eps={eps:.3e} grid {n1}x{n2} dt={dt:.4f}", flush=True)
while s < smax-1e-9:
    for _ in range(st):
        a = nl(h); b = nl(Q*(h+dt/2*a)); c = nl(Q*h+dt/2*b); d = nl(Q*Q*h+dt*Q*c); h = Q*Q*h+dt/6*(Q*Q*a+2*Q*(b+c)+d)
        p0, q0, _t = f(s); p1, q1, _t = f(s+dt/2); p2, q2, tau = f(s+dt); ph += dt/6*(p0+4*p1+p2); da += dt/6*(q0+4*q1+q2); s += dt
    if abs(s-round(s)) < 1e-6 and (round(s) in (1, 2, 3, 4, 6, 8) or round(s) % 4 == 0):
        th = irfft2(h, s=sh); g = np.hypot(irfft2(d1*h, s=sh), irfft2(d2*h, s=sh))
        ap = np.exp(-eps*s)*np.sin(ZZ)+np.exp(-da)[None]*np.cos(XX-N*tau*np.cos(ZZ)+ph[None])/N
        tail = np.sqrt((np.abs(h[:, int(0.8*n2/3):])**2).sum()/(np.abs(h)**2).sum())
        print(f"  s={s:5.1f} sup|grad|={g.max():8.3f} ratio={g.max()/2**.5:7.3f}  s*exp(-damping)={(tau*np.exp(-da[n2//4])):7.3f}  N^2 sup|Th-lead|={N**2*np.abs(th-ap).max():9.3f}  tail={tail:.1e}", flush=True)
