"""SQG with small viscosity in the symmetry class of Theorem B+: datum cos x2 (1-q(x1)), slits of half-width rho at x1 = 0, pi.
x1-period pi.  Prints sup|grad|, A(t), psi(O,t), E = I-H (must decrease), ||Theta_perp||^2 versus the bound (3.3), number of
alternations of Theta on x1 = 0, and the share of the L2 norm in the last quarter of the spectrum (tail; resolved if << 1e-2).
Arguments: n1 n2 rho kappa T."""
import sys, numpy as np
from numpy.fft import rfft2, irfft2
n1, n2 = int(sys.argv[1]), int(sys.argv[2]); rho = float(sys.argv[3]); kap = float(sys.argv[4]); T = float(sys.argv[5])
x1 = np.pi*np.arange(n1)/n1; x2 = 2*np.pi*np.arange(n2)/n2; X, Y = np.meshgrid(x1, x2, indexing='ij'); sh = (n1, n2)
def chi(s):
    s = np.abs(s); t = np.clip((s-.5)/.5, 1e-12, 1-1e-12); e = lambda r: np.exp(-1/r); return np.where(s <= .5, 1., np.where(s >= 1, 0., e(1-t)/(e(1-t)+e(t))))
d = np.minimum(X, np.pi-X); th0 = np.cos(Y)*(1-chi(d/rho)); h = rfft2(th0)
k1 = 2*np.fft.fftfreq(n1, 1/n1)[:, None]; k2 = np.arange(n2//2+1)[None]; lam = np.hypot(k1, k2); il = np.zeros_like(lam); il[lam > 0] = 1/lam[lam > 0]
kmax = min(n1, n2/2)*2/3; mask = ((np.abs(k1) < 2*n1/3) & (k2 < n2/3)).astype(float); d1, d2 = 1j*k1, 1j*k2
def nl(h): p = h*il; return -mask*rfft2(-irfft2(d2*p, s=sh)*irfft2(d1*h, s=sh)+irfft2(d1*p, s=sh)*irfft2(d2*h, s=sh))
dt = 1.6/max(2*n1/3, n2/3); st = int(np.ceil(1/dt)); dt = 1/st; Q = np.exp(-kap*lam*dt/2); area = 2*np.pi**2*2   # whole torus
c0 = None; t = 0.0
def report(t, h):
    global c0
    th = irfft2(h, s=sh); g = np.hypot(irfft2(d1*h, s=sh), irfft2(d2*h, s=sh)).max(); psi = irfft2(h*il, s=sh)
    A = 2*np.mean(th*np.cos(Y)); perp = np.mean((th-A*np.cos(Y))**2)*4*np.pi**2; bd = 2*np.mean((np.cos(Y)-th0)**2)*4*np.pi**2
    v = th[0]; up = v[1:n2//4+1]; hi = 0.5*np.sin(rho); lab = np.where(up > 1.5*hi, 1, np.where(up < .5*hi, 0, -1)); lab = lab[lab >= 0]; alt = np.count_nonzero(np.diff(lab))
    tail = np.sqrt((np.abs(h[lam > .75*min(2*n1/3, n2/3)])**2).sum()/(np.abs(h)**2).sum())
    E = np.mean(th*th-th*psi)*4*np.pi**2
    if c0 is None: c0 = g
    print(f"t={t:5.1f} sup|grad|={g:8.3f} ratio={g/c0:6.3f} A={A:.4f} psi(O)={psi[0,0]:.4f} E={E:.5f} perp^2={perp:.3f} <= {bd:.3f}  alternations(upper half)={alt} tail={tail:.1e}", flush=True)
report(0, h)
for i in range(int(T)):
    for _ in range(st):
        a = nl(h); b = nl(Q*(h+dt/2*a)); c = nl(Q*h+dt/2*b); e = nl(Q*Q*h+dt*Q*c); h = Q*Q*h+dt/6*(Q*Q*a+2*Q*(b+c)+e)
    t += 1
    if i % 2 == 1: report(t, h)
