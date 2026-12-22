# Paper audit 1, numerical sanity checks (not used in any proof). Usage: python3 check_steps.py
# (1) partition of unity (2.2) and expansion (2.4) for u_T; (2) Lemma 2.4; (3) identity (3.2) and the bounds (3.3) of Lemma 3.1;
# (4) identity (4.10) for a small finite tree with random coefficients is algebra and is not tested; (5) the splitting f_{n,l} before (5.9).
import numpy as np
k = np.arange(1, 401)[:, None]; a = 1/(4.*k**2); TAIL = np.pi**4/90/16-np.sum(a**2)   # sum of a_k^2 over k>400
def chi_hat(x):
    x = np.atleast_1d(np.asarray(x, float)); return np.prod(np.sinc(a*x[None]/np.pi), axis=0)*np.exp(-x**2*TAIL/6)
psi = lambda t: np.sinc(2*np.asarray(t)/np.pi)*2/np.pi*chi_hat(t)                      # hat psi = 1_[-2,2]*chi_1
kchk = lambda t: np.sinc(np.asarray(t)/2/np.pi)/(2*np.pi)*chi_hat(np.asarray(t)/2)      # kappa = 1_[-1/2,1/2)*chi_{1/2}
zhat = lambda t: 3*np.sinc(1.5*np.asarray(t)/np.pi)*chi_hat(np.asarray(t)/2)            # zeta = 1_[-3/2,3/2]*chi_{1/2}
s = np.linspace(0, 400, 160001); ZS = zhat(s)
xg = np.linspace(0, 2.2, 2201); zg = np.array([np.trapezoid(ZS*np.cos(x*s), s)/np.pi for x in xg]); zeta = lambda x: np.interp(np.abs(x), xg, zg, right=0.)
print('(2.2) max |sum psi(t-j) - 1| =', max(abs(np.sum(psi(t-np.arange(-400, 401)))-1) for t in (0., .3, 1.7)), '  zeta(.9), zeta(1.5), zeta(2.05) =', zeta(.9), zeta(1.5), zeta(2.05))
def V(x, L, M):
    x = np.asarray(x, float); S = np.sin(x/2); ok = np.abs(S) > 1e-9; D = np.ones_like(x); D[ok] = np.sin(L*x[ok]/2)/(L*S[ok]); return np.abs(D)**(2*M)
for L, M in ((20, 2), (151, 3), (400, 10)):
    n = 2**15; x = 2*np.pi*np.arange(n)/n-np.pi; v = V(x, L, M); beta = v.mean(); v = v/beta; e = 2*np.pi/L
    print(f'Lemma 2.4 L={L} M={M}: max V/(2 pi L sqrt M) = {v.max()/(2*np.pi*L*M**.5):.3f}, max off (-eps,eps) / bound = {v[np.abs(x) >= e].max()/(2*np.pi*L*M**.5*4.**-M):.4f}')
# Lemma 3.1 with eta=1, T=3
eta, T = 1., 3.; eps = eta/(8*T); L = int(np.ceil(2*np.pi/eps)); M = int(np.ceil(T)); K = M*L
n = 2**17; x = 2*np.pi*np.arange(n)/n; y = np.where(x > np.pi, x-2*np.pi, x); v = V(y, L, M); v /= v.mean(); th = zeta(y/eps)*(np.abs(y) < 2*eps)
Gn, Hn = np.fft.fft(v*th)/n, np.fft.fft(v*(1-th))/n; fr = np.fft.fftfreq(n, 1/n); NN = 20000; sel = np.abs(fr) <= NN; fr, Gn, Hn = fr[sel], Gn[sel], Hn[sel]
t = np.arange(-260, 260, .02); u = psi(t)*(1-zeta(t/T)); J, Mm = np.arange(-120, 121), np.arange(-14, 15)
c = np.array([[np.sum(u*kj*np.exp(-1j*m*t))*.02 for m in Mm] for kj in (kchk(j-t) for j in J)])
tt = np.array([.0, .21, 1.3, 2.9, 3.4, 5.2, 7.7, -4.6]); rec = sum(c[i, l]*np.exp(1j*m*tt)*psi(tt-j) for i, j in enumerate(J) for l, m in enumerate(Mm))
print('(2.4) for u_T: max error =', np.abs(rec-psi(tt)*(1-zeta(tt/T))).max(), '  max |u_T| =', np.abs(u).max())
for lam in (1., 3.7, 41.):
    vt = np.array([V(np.array([(lam*q+np.pi) % (2*np.pi)-np.pi]), L, M)[0] for q in tt])/np.mean(V(y, L, M)); ph = (lam*tt+np.pi) % (2*np.pi)-np.pi
    b = psi(tt)*zeta(tt/T)*vt*zeta(ph/eps)*(np.abs(ph) < 2*eps)
    gg = np.array([np.sum(Gn*np.exp(1j*fr*lam*q)) for q in tt]); hh = np.array([np.sum(Hn*np.exp(1j*fr*lam*q)) for q in tt]); rhs = b+rec*gg+psi(tt)*hh
    td = np.linspace(-2*T, 2*T, 2000001); pd = (lam*td+np.pi) % (2*np.pi)-np.pi; meas = np.mean((np.abs(pd) < 2*eps) & (np.abs(td) < 2*T))*4*T
    print(f'(3.2) lambda={lam}: max |lhs-rhs| = {np.abs(psi(tt)*vt-rhs).max():.2e} (sup V = {v.max():.0f});  |supp b| <= {meas:.3f} <= eta = {eta}')
# splitting of a function f into D pieces: f_l(t) = (2 pi/D) sum_h kchk(2 pi h/D) e^{2 pi i h l/D} f(t-2 pi h/D); sum over l and spectrum of f_l
f = lambda t: np.exp(-t**2/8)*np.cos(3*t); D = 8; h = np.arange(-600, 601); w = 2*np.pi/D*kchk(2*np.pi*h/D)
fl = [np.array([np.sum(w*np.exp(2j*np.pi*h*l/D)*f(q-2*np.pi*h/D)) for q in tt]) for l in range(D)]; print('sum_l f_{n,l} = f_n: max error =', np.abs(sum(fl)-f(tt)).max(), '  constant in (5.9) for D=1,8,64:', [round(float(np.sum(2*np.pi/d*np.abs(kchk(2*np.pi*np.arange(-4000, 4001)/d))*(1+2*np.pi*np.abs(np.arange(-4000, 4001))/d)**6)), 1) for d in (1, 8, 64)])
