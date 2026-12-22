# Curated by Paata Ivanisvili
"""Hostile test of the whole chain (2), (3), (5), (6), Lemma A(b) for n = 2 and n = 3, with a complex function F without symmetry.
g = f^ is computed on rays from the closed form of the radial integral (Faddeeva function); nothing is taken from the proof except the definitions."""
import numpy as np
from scipy.special import wofz, gamma, gammaln, sph_harm_y
rng = np.random.default_rng(11)

def radial(n, a, b):            # int_0^oo r^(n-1) exp(-a r^2 - i b r) dr, n = 2, 3
    I0 = .5*np.sqrt(np.pi/a)*wofz(-b/2/np.sqrt(a)); I1 = (1-1j*b*I0)/2/a
    return I1 if n == 2 else (I0-1j*b*I1)/2/a

def run(n, k, F, dirs, W, X, dirsW, Fhat):
    p, q = n/(n-k), n/k; om = 2*np.pi**(n/2)/gamma(n/2); kap = (n-k)/2; c = np.pi**kap/gamma(kap)
    F = F*(om/(np.abs(F)**p@W))**(1/p); N = np.abs(F)**(-1/(n-k)); u = F/np.abs(F)
    # log grid on the rays
    v = np.linspace(-9, 4.2, 1500); r = np.exp(v); dv = v[1]-v[0]
    C = dirs@X.T                                   # cosines
    g = np.empty((len(dirs), len(r)), complex)
    for i in range(len(dirs)):
        for lo in range(0, len(r), 100):
            rr = r[lo:lo+100]; b = 2*np.pi*rr[:, None]*C[i][None, :]
            g[i, lo:lo+100] = radial(n, np.pi*N**2, b)@(u*W)
    A = (g*r**k).sum(1)*dv+g[:, 0]*r[0]**k/k       # int r^(k-1) g dr
    m0 = .5*np.pi**(-kap)*gamma(kap); err2 = np.abs(A/m0-Fhat(F)).max()/np.abs(Fhat(F)).max()
    Q2 = [((np.abs(g)**Q*r**n).sum(1)*dv)@dirsW*Q**(n/2) for Q in (2, 2.5, 3, 4, 6)]
    pl = []
    for s in (.8, .4, .1):
        sh = np.array([np.interp(v+.5*np.log(s), v, g[i].real)+1j*np.interp(v+.5*np.log(s), v, g[i].imag) for i in range(len(dirs))])
        pl.append((((g*np.conj(sh)*r**n).sum(1)*dv)@dirsW)*(1+s)**(n/2))
    # J on every ray
    y, wy = np.polynomial.legendre.leggauss(40); y = (y+1)/2; wy = wy/2; S = y**4; wS = 4*y**3*wy; z = y; Xx = 1+(z/(1-z))**2; wX = 2*z/(1-z)**3*wy
    w = (Xx**(kap-1)-Xx**(k/2-1))/(Xx+1); J = np.zeros(len(dirs))
    for s, ws in zip(S, wS):
        for i in range(len(dirs)):
            sh = np.interp(v+.5*np.log(s), v, g[i].real)+1j*np.interp(v+.5*np.log(s), v, g[i].imag)
            J[i] += c*ws*s**(kap-1)*((g[i]*np.conj(sh)).real*r**n).sum()*dv
    J += c*sum(wx*ww*((np.abs(g)**(x+1)*r**n).sum(1)*dv) for x, wx, ww in zip(Xx, wX, w))
    AG = .5*np.pi**(-k/2)*gamma(k/2); JG = k/n*AG; ratio3 = J/(JG*(np.abs(A)/AG)**q)
    print('n=%d k=%.2g: error of (2) %.1e | Q^(n/2) int|g|^Q, Q=2,2.5,3,4,6: %s | (1+s)^(n/2) int g conj g(sqrt s .), s=.8,.4,.1: %s' % (n, k, err2, ' '.join('%.5f' % x for x in Q2), ' '.join('%.5f%+.0ei' % (x.real, x.imag) for x in pl)))
    print('      min over the rays of J[a]/(J[G](|A[a]|/A[G])^q) = %.5f (>= 1); int_S J[a_theta] / (omega J[G]) = %.5f (<= 1); int_S|F^|^q / its bound = %.5f' % (ratio3.min(), J@dirsW/om/JG, (np.abs(A)**q@dirsW)/om/AG**q), flush=True)

for k in (.7, .3):
    n = 2; M = 1024; ph = np.arange(M)*2*np.pi/M; X = np.stack([np.cos(ph), np.sin(ph)], 1); W = np.full(M, 2*np.pi/M); st = 16; D = X[::st]; dW = np.full(len(D), 2*np.pi/len(D))
    def Fhat(F):
        m = np.fft.fftfreq(M, 1/M); cf = np.fft.fft(F)/M; l = np.abs(m); gm = (-1j)**(l % 4)*np.exp((n/2-k)*np.log(np.pi)+gammaln((k+l)/2)-gammaln((n-k+l)/2)); return (np.fft.ifft(cf*gm)*M)[::st]
    run(n, k, np.exp(.8*np.cos(ph)+.5*np.sin(2*ph)+1j*(.9*np.sin(ph)+.4*np.cos(3*ph))), D, W, X, dW, Fhat)
    run(n, k, (1+1.5*np.exp(-6*np.sin(ph)**2)+.8*np.exp(-9*np.cos(ph-.6)**2))**(n-k)+0j, D, W, X, dW, Fhat)
n = 3; k = 1.0; x, w = np.polynomial.legendre.leggauss(48); ph = np.arange(96)*2*np.pi/96; T, P = np.meshgrid(np.arccos(x), ph, indexing='ij'); X = np.array([np.sin(T)*np.cos(P), np.sin(T)*np.sin(P), np.cos(T)]).reshape(3, -1).T; W = (np.repeat(w[:, None], 96, 1)*2*np.pi/96).ravel()
x2, w2 = np.polynomial.legendre.leggauss(8); ph2 = np.arange(12)*2*np.pi/12+.1; T2, P2 = np.meshgrid(np.arccos(x2), ph2, indexing='ij'); D = np.array([np.sin(T2)*np.cos(P2), np.sin(T2)*np.sin(P2), np.cos(T2)]).reshape(3, -1).T; dW = (np.repeat(w2[:, None], 12, 1)*2*np.pi/12).ravel()
idx = [(l, m) for l in range(19) for m in range(-l, l+1)]
def Fhat3(F):
    out = 0
    for l, m in idx:
        cf = (np.conj(sph_harm_y(l, m, T, P)).ravel()*W)@F; out = out+cf*(-1j)**(l % 4)*np.exp((n/2-k)*np.log(np.pi)+gammaln((k+l)/2)-gammaln((n-k+l)/2))*sph_harm_y(l, m, T2, P2).ravel()
    return out
run(n, k, np.exp(.6*X[:, 0]+.5*X[:, 1]*X[:, 2]+1j*(.7*X[:, 2]+.5*X[:, 0]*X[:, 1])), D, W, X, dW, Fhat3)
run(n, k, (1+.9*X[:, 0]**2-.6*X[:, 1]**4+.5*X[:, 2]*X[:, 0])**2+0j, D, W, X, dW, Fhat3)
