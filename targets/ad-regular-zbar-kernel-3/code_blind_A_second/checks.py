# Curated by Paata Ivanisvili
# Evidence only; no proof uses these numbers.
# (1) First order of T_K 1 on a graph: p.v. int K(z-w) ds(w) on y = eps h(x) is -3 i eps (pi |d/dx| h) + O(eps^2)   (Lemma 5.2).
# (2) Linear dependence on the deviation (Lemma 5.1): E_phi[C^j], j = 1, 2, for density one on the graph y = eps h(x) minus its flat value is O(eps).
# (3) Flat value: for H^1 on R, <S_{zeta^j}, phi> = mean of (theta c)^j over theta in [-1,1] times int phi, c = -i pi.
# (4) Zero periods at a pole on a curve that crosses the support: line of density D, N = k/D: oint z^m e^{NC} dz = 0, and != 0 for N = (k+1/2)/D.
# (5) The form Theta_s = G w_s - z w_{s+N} (Prop. 3.2, k = 1) on circles that cross a line: zero period for all s.
import numpy as np, functools
print = functools.partial(print, flush=True)
h = lambda x: np.exp(-x*x); dh = lambda x: -2*x*np.exp(-x*x)
K = lambda z: np.conj(z)/z**2
xi = np.fft.fftfreq(2**18, 1280/2**18)*2*np.pi; X = -640 + 1280*np.arange(2**18)/2**18
Lh = np.fft.ifft(abs(xi)*np.fft.fft(h(X))).real
gx, gw = np.polynomial.legendre.leggauss(40)
ed = np.concatenate([[0], 2.0**np.arange(-14, 8)]); T = ((ed[1:] + ed[:-1])[:, None]/2 + (ed[1:] - ed[:-1])[:, None]/2*gx).ravel(); WT = ((ed[1:] - ed[:-1])[:, None]/2*gw).ravel()
for eps in (1e-2, 1e-3):
    for x in (0.0, 0.7):
        f = lambda t: K((-t) + 1j*eps*(h(x) - h(x + t)))*np.sqrt(1 + (eps*dh(x + t))**2)
        v = np.sum(WT*(f(T) + f(-T))) - 3j*eps*h(x)*2/ed[-1];   # the last term is the tail |t| > 128
        p = -3j*np.pi*np.interp(x, X, Lh)
        print("(1) eps=%g x=%.1f  T_K1/eps = %.5f%+.5fi   predicted %.5f%+.5fi" % (eps, x, (v/eps).real, (v/eps).imag, p.real, p.imag))
g16, w16 = np.polynomial.legendre.leggauss(16); ed2 = np.concatenate([[0], 2.0**np.arange(-13, 3), [7.0]])
U = ((ed2[1:] + ed2[:-1])[:, None]/2 + (ed2[1:] - ed2[:-1])[:, None]/2*g16).ravel(); WU = ((ed2[1:] - ed2[:-1])[:, None]/2*w16).ravel(); U = np.concatenate([-U, U]); WU = np.concatenate([WU, WU])
def C(z, eps):                       # Cauchy transform of the graph measure minus that of the line, plus -i pi sgn(side); graded nodes around Re z
    t = z.real[:, None] + U; q = z[:, None]
    return (WU*(np.sqrt(1 + (eps*dh(t))**2)/(q - t - 1j*eps*h(t)) - 1/(q - t))).sum(1)
def Ephi(j, eps):                    # -1/pi int C^{j+1}/(j+1) dbar phi dA / int phi dmu ; phi = g(x) k(y), k = 1 near the graph so that dbar phi lives off E in y, crossing in x by quadrature in graph coordinates
    g = lambda x: np.exp(-x*x/2); dg = lambda x: -x*np.exp(-x*x/2)
    x = np.linspace(-5, 5, 101); dx = x[1] - x[0]; y, wy = np.polynomial.legendre.leggauss(12); tot = 0
    kk = lambda s: np.exp(-(np.maximum(abs(s) - .5, 0)/.5)**4*4); dk = lambda s: np.gradient(kk(s), s)
    for side in (1, -1):
        e2 = np.array([0, .003, .012, .05, .2, .5, 1, 1.8]); s = np.concatenate([(b + a)/2 + (b - a)/2*y for a, b in zip(e2[:-1], e2[1:])]); ws = np.concatenate([(b - a)/2*wy for a, b in zip(e2[:-1], e2[1:])])
        d = 1e-5; dks = (kk(s + d) - kk(s - d))/(2*d)
        for xx in x:
            z = xx + 1j*(eps*h(xx) + side*s); c = C(z, eps) - 1j*np.pi*np.sign(z.imag); phix = dg(xx)*kk(s) - g(xx)*dks*side*eps*dh(xx); phiy = g(xx)*dks*side
            tot += dx*np.sum(ws*c**(j + 1)/(j + 1)*0.5*(phix + 1j*phiy))
    return -tot/np.pi/(np.sum(dx*g(x)*np.sqrt(1 + (eps*dh(x))**2)))
for j in (1, 2):
    f0 = Ephi(j, 0.0); print("(3) j=%d flat value computed %.6f%+.6fi, exact %.6f" % (j, f0.real, f0.imag, (0 if j % 2 else -np.pi**2/(j + 1))))
    for eps in (.04, .02, .01): d = Ephi(j, eps) - f0; print("(2) j=%d eps=%.2f  |deviation|/eps = %.5f" % (j, eps, abs(d)/eps))
n = 200000; th = 2*np.pi*(np.arange(n) + .5)/n; D = 0.8; z0, R = .3 + .25j, 1.1; z = z0 + R*np.exp(1j*th); dz = 1j*R*np.exp(1j*th)*2*np.pi/n; Cz = -1j*np.pi*D*np.sign(z.imag)
for N in (1/D, 2/D, 1.5/D): print("(4) N*D=%.1f  moments m=0,1,2:" % (N*D), " ".join("%.1e" % abs(np.sum(z**m*np.exp(N*Cz)*dz)) for m in range(3)))
gam = lambda t: (np.pi*D*t/np.tan(np.pi*D*t) - 1)/t
N = 1/D; G = np.cumsum(np.exp(N*Cz)*dz) - .5*np.exp(N*Cz)*dz; om = lambda t: np.exp(t*Cz)*(np.conj(dz) - t*(Cz - gam(t))*dz)
for s in (.3 + .2j, -1.1 + .4j, 2.2 - .7j): print("(5) s=%s  period of Theta_s: %.1e   (size of its two parts %.2f)" % (s, abs(np.sum(G*om(s) - z*om(s + N))), np.sum(abs(G*om(s)))))
