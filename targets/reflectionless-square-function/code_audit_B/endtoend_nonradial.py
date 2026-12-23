# Curated by Paata Ivanisvili
# Hostile audit B: Theorem 4(b) of constructor_A.md tested end to end in R^3 for densities without any symmetry (sums of off-centre Gaussians; also a signed density).
# Left: Q_0(rho) from its definition, with w and grad w in closed form (Kummer functions) and a 3D quadrature.  Right: sum_{l,m} int beta_l |h_lm|^2 d xi with h_lm from an FFT in log|y|.
import numpy as np
from scipy.special import hyp1f1, gamma, lpmv, loggamma
from scipy.interpolate import CubicSpline
rng = np.random.default_rng(11)
nth, nph = 44, 88; cz, wz = np.polynomial.legendre.leggauss(nth); ph = 2*np.pi*np.arange(nph)/nph; sz = np.sqrt(1-cz**2)
om = np.stack([np.outer(sz, np.cos(ph)), np.outer(sz, np.sin(ph)), np.outer(cz, np.ones(nph))], -1); wom = np.outer(wz, np.ones(nph))*2*np.pi/nph
T0, T1, nt = -34.0, 2.6, 1536; PAD = 8; tau = T0+(T1-T0)*np.arange(nt)/nt; dt = tau[1]-tau[0]; LM = 34
def dens(cs, a, A, y): return sum(Ai*np.exp(-((y-c)**2).sum(-1)/(2*ai**2)) for c, ai, Ai in zip(cs, a, A))
TAB = {}
def kummer(al, be, x):                                           # 1F1(al,be,-x), x>=0, cubic spline in log(1+x), error < 1e-10
    if (al, be) not in TAB: g = np.linspace(0, np.log(1+4e4), 60001); TAB[al, be] = CubicSpline(g, hyp1f1(al, be, -np.expm1(g)))
    return TAB[al, be](np.log1p(x))
def pot(cs, a, A, y, p):                                        # w = -(1/p) int |y-z|^{-p} rho dz, and y.grad w
    w = 0; g = 0
    for c, ai, Ai in zip(cs, a, A):
        r2 = ((y-c)**2).sum(-1); C = Ai*(2*np.pi*ai**2)**1.5*(2*ai**2)**(-p/2)*gamma((3-p)/2)/gamma(1.5); u = r2/(2*ai**2)
        w = w-C/p*kummer(p/2, 1.5, u); g = g+C/p*(p/3)/ai**2*kummer(p/2+1, 2.5, u)*((y-c)*y).sum(-1)
    return w, g
def Ylm(l, m):                                                   # real orthonormal spherical harmonic on the grid
    N = np.sqrt((2*l+1)/(4*np.pi)*np.exp(loggamma(l-abs(m)+1)-loggamma(l+abs(m)+1)).real); P = lpmv(abs(m), l, cz)
    return N*P*(1 if m == 0 else np.sqrt(2)), (np.cos(m*ph) if m >= 0 else np.sin(-m*ph))
def klog(l, xi, s, ka, d=3):
    si = s+ka/2; i = 1j*xi; return np.exp(loggamma((l+si+i)/2)+loggamma((l-1+ka/2-i)/2+0j)-loggamma((l+d-si-i)/2)-loggamma((l+d+1-ka/2+i)/2))
def run(s, ka, cs, a, A):
    d = 3; sp = s+ka; si = s+ka/2; p = sp-1; w0 = pot(cs, a, A, np.zeros((1, 3)), p)[0][0]
    H = np.zeros((nt, nth, nph)); Q = 0.0
    for i in range(nt):
        y = np.exp(tau[i])*om; rho = dens(cs, a, A, y); H[i] = np.exp((d-si)*tau[i])*rho
        if tau[i] > -22:
            w, g = pot(cs, a, A, y, p); Q += dt*np.exp((d-s-1)*tau[i])*(wom*rho*(g-(1-ka/2)*(w-w0))).sum()
    xi = 2*np.pi*np.fft.fftfreq(PAD*nt, dt); dxi = 2*np.pi/(PAD*nt*dt); xi[0] = 1e-9
    c = np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2)); S = 0.0; Fph = np.fft.rfft(H*(2*np.pi/nph), axis=2); parts = []
    for l in range(LM+1):
        beta = c*xi*klog(l, xi, s, ka).imag; P = 0.0; assert (beta[1:] > 0).all()
        for m in range(l+1):
            N, _ = Ylm(l, m); h = (Fph[:, :, m]*(wz*N)[None]).sum(1)   # h.real <-> cos, -h.imag <-> sin
            for comp in ([h.real] if m == 0 else [h.real, -h.imag]): P += dxi*(beta*np.abs(np.fft.fft(comp, PAD*nt)*dt)**2).sum()
        S += P; parts.append(P)
    return Q, S, parts
for (s, ka) in [(1.2, 1.3), (1.25, 0.4), (1.5, 1.2), (1.9, 0.6), (1.1, 1.75)]:
    n = 4; cs = rng.normal(size=(n, 3))*0.8; a = rng.uniform(.35, .7, n); A = rng.uniform(.3, 1, n)
    Q, S, parts = run(s, ka, cs, a, A); Q2, S2, _ = run(s, ka, cs, a, A*np.array([1, -1, 1, -1]))
    print(f"s={s} kappa={ka}: Q_0 definition {Q:.10f}  spectral {S:.10f}  rel. diff {abs(Q-S)/abs(Q):.1e} | shares of l=0,1,2,3: {np.round(np.array(parts[:4])/S, 3)} | signed density {Q2:.8f} {S2:.8f} {abs(Q2-S2)/abs(Q2):.1e}", flush=True)
