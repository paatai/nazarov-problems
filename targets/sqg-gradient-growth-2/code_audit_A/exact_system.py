"""Check of (B1): integrate the transformed system
   G_s = F_z d_Z L^-1 G - N^-1 (B-<B>) - eps N L G,  F_s = -eps|d_z|F - N^-2 <B>,  b_s = H F,
   B = d_z(L^-1 G) d_Z G - d_Z(L^-1 G) d_z G,  L_j = exp(iNjb)(j^2 - N^-2 d_z^2)^{1/2} exp(-iNjb),
and compare Theta = F + N^-1 G(N(x1-b),x2) with a direct pseudospectral solution of
   Theta_s + v.grad Theta + eps Lambda Theta = 0, v = (d2,-d1)Lambda^-1 Theta."""
import sys, numpy as np
from numpy.fft import fft, ifft, rfft2, irfft2, fft2, ifft2
N, n1, n2 = [int(a) for a in sys.argv[1:4]]; smax = float(sys.argv[4]); eps = float(sys.argv[5])/N; REF = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
X = 2*np.pi*np.arange(n1)/n1; z = 2*np.pi*np.arange(n2)/n2
j = np.fft.fftfreq(n1, 1/n1); k = np.fft.fftfreq(n2, 1/n2)
mj = np.abs(j) < n1/3; mk = np.abs(k) < n2/3
dz = lambda g: ifft(1j*k*fft(g, axis=-1), axis=-1)
Hil = lambda f: ifft(1j*np.sign(k)*fft(f)).real
absd = lambda f: ifft(np.abs(k)*fft(f)).real
def Lpow(Gj, b, p):      # Gj[j,z] modes in Z
    out = np.zeros_like(Gj)
    for a, jj in enumerate(j):
        if jj == 0 or not mj[a]: continue
        e = np.exp(1j*N*jj*b); out[a] = e*ifft(fft(Gj[a]/e)*(jj**2+(k/N)**2)**(p/2))
    return out
def rhs(S):
    Gj, F, b = S
    Li = Lpow(Gj, b, -1); J = 1j*j[:, None]
    ph = lambda A: ifft(A, axis=0)*n1                      # modes -> values in Z
    Bv = (ph(dz(Li))*ph(J*Gj)-ph(J*Li)*ph(dz(Gj))).real
    Bm = ifft(fft(fft(Bv, axis=0)/n1, axis=-1)*mk, axis=-1); B0 = Bm[0].real.copy(); Bm[0] = 0; Bm[~mj] = 0
    dG = dz(F).real[None]*J*Li-Bm/N
    if eps > 0: dG = dG-eps*N*Lpow(Gj, b, 1)
    dG[0] = 0
    return [dG, -eps*absd(F)-B0/N**2, Hil(F)]
Gj = np.zeros((n1, n2), complex); Gj[1] = Gj[-1] = 0.5
S = [Gj, np.sin(z), np.zeros(n2)]
# direct solver, axes (X,z)
J2 = np.fft.fftfreq(n1, 1/n1)[:, None]; K2 = np.arange(n2//2+1)[None]; lam = np.sqrt(N**2*J2**2+K2**2); il = np.zeros_like(lam); il[lam > 0] = 1/lam[lam > 0]
msk = ((np.abs(J2) < n1/3) & (K2 < n2/3)).astype(float); d1 = 1j*N*J2; d2 = 1j*K2; sh = (n1, n2)
nl = lambda h: -msk*rfft2(irfft2(d2*il*h, s=sh)*irfft2(d1*h, s=sh)-irfft2(d1*il*h, s=sh)*irfft2(d2*h, s=sh))-eps*lam*h
XX, ZZ = np.meshgrid(X, z, indexing='ij'); h = rfft2(np.sin(ZZ)+np.cos(XX)/N)
dt = 1/np.ceil(N*n1/3*0.5*REF); st = int(round(1/dt)); add = lambda S, D, c: [a+c*d for a, d in zip(S, D)]
print(f"N={N} eps={eps:.2e} n1={n1} n2={n2} dt={dt:.4f}")
for it in range(1, int(smax)+1):
    for _ in range(st):
        a = nl(h); b_ = nl(h+dt/2*a); c = nl(h+dt/2*b_); d = nl(h+dt*c); h = h+dt/6*(a+2*b_+2*c+d)
    ss = max(1, int(np.ceil(0.6*n2/N))); ds = 1/ss
    for _ in range(ss):
        a = rhs(S); b_ = rhs(add(S, a, ds/2)); c = rhs(add(S, b_, ds/2)); d = rhs(add(S, c, ds))
        S = [u+ds/6*(p+2*q+2*r+t) for u, p, q, r, t in zip(S, a, b_, c, d)]
    th = irfft2(h, s=sh)
    Tj = S[0]*np.exp(-1j*N*j[:, None]*S[2][None])/N; T = (ifft(Tj, axis=0)*n1).real+S[1][None]
    print(f"  s={it}: sup|Theta_direct - Theta_system| = {np.abs(th-T).max():.2e}   N^2 sup|F-e^(-eps s) sin z| = {N**2*np.abs(S[1]-np.exp(-eps*it)*np.sin(z)).max():.3f}   sup|G| = {np.abs(ifft(S[0],axis=0)*n1).max():.3f}", flush=True)
