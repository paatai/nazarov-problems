"""Iteration (B3) of Appendix B on the real line: sup-norm differences of successive iterates."""
import sys, numpy as np
from numpy.fft import fft, ifft
N, n2 = int(sys.argv[1]), int(sys.argv[2]); smax = float(sys.argv[3]); nt = int(sys.argv[4]); n1 = 12
eps = 1/(N*smax**2); s = np.linspace(0, smax, nt+1); ds = s[1]
z = 2*np.pi*np.arange(n2)/n2; k = np.fft.fftfreq(n2, 1/n2); j = np.fft.fftfreq(n1, 1/n1); mj = np.abs(j) < n1/3; mk = np.abs(k) < n2/3; J = 1j*j[:, None]
dz = lambda g: ifft(1j*k*fft(g, axis=-1), axis=-1)
tau = (1-np.exp(-eps*s))/eps
def cum(f): c = np.zeros_like(f); c[1:] = np.cumsum((f[1:]+f[:-1])*ds/2, axis=0); return c
def T(G, f):
    fh = fft(f, axis=-1); F_z = np.exp(-eps*s)[:, None]*np.cos(z)+ifft(1j*k*fh, axis=-1).real/N**2
    Hf = cum(ifft(1j*np.sign(k)*fh, axis=-1).real); b = tau[:, None]*np.cos(z)+Hf/N**2; bz = dz(b).real; m = np.sqrt(1+bz**2)
    q = np.zeros_like(G); B0 = np.zeros((nt+1, n2)); lam = np.zeros_like(G)
    for i in range(nt+1):
        Li = np.zeros((n1, n2), complex); L = np.zeros((n1, n2), complex)
        for a, jj in enumerate(j):
            if jj == 0 or not mj[a]: continue
            e = np.exp(1j*N*jj*b[i]); w = fft(G[i, a]/e); r = np.sqrt(jj**2+(k/N)**2); Li[a] = e*ifft(w/r); L[a] = e*ifft(w*r)
            lam[i, a] = 1j*np.sign(jj)*F_z[i]/m[i]-eps*N*abs(jj)*m[i]
        ph = lambda A: ifft(A, axis=0)*n1
        Bv = (ph(dz(Li))*ph(J*G[i])-ph(J*Li)*ph(dz(G[i]))).real
        Bm = ifft(fft(fft(Bv, axis=0)/n1, axis=-1)*mk, axis=-1); B0[i] = Bm[0].real; Bm[0] = 0; Bm[~mj] = 0
        aj = np.abs(j)[:, None]; aj1 = np.where(aj > 0, aj, 1)
        q[i] = J*F_z[i]*(Li-G[i]/(aj1*m[i]))-Bm/N-eps*N*(L-aj*m[i]*G[i]); q[i, 0] = 0; q[i, ~mj] = 0
    Lam = cum(lam); E = np.exp(Lam); G0 = np.zeros((n1, n2), complex); G0[1] = G0[-1] = .5
    Gp = E*(G0[None]+cum(q/E)); bh = fft(B0, axis=-1); fp = np.zeros_like(bh)
    d = np.exp(-eps*ds*np.abs(k))
    for i in range(nt): fp[i+1] = d*fp[i]-ds/2*(d*bh[i]+bh[i+1])
    return Gp, ifft(fp, axis=-1).real
G = np.zeros((nt+1, n1, n2), complex); f = np.zeros((nt+1, n2)); out = []
for it in range(6):
    Gn, fn = T(G, f); out.append((np.abs(ifft(Gn-G, axis=1)*n1).max(), np.abs(fn-f).max())); G, f = Gn, fn
print(f"N={N} s_max={smax}: sup|G_(k+1)-G_k| =", '  '.join(f"{a:.2e}" for a, _ in out), "  sup|f_(k+1)-f_k| =", '  '.join(f"{b:.1e}" for _, b in out), flush=True)
