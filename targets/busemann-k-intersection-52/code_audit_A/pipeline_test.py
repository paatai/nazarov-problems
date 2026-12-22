# Curated by Paata Ivanisvili
"""Hostile test of the chain (2), (3), (5), (6), Lemma A(b) for n = 2 and complex functions F on the circle without symmetry (n = 3, 5, 7: pipeline_zonal.py).
g = f^ on rays from the closed form of the radial integral (Faddeeva function); nothing is taken from the proof except the definitions.
Two grids; the first number of each line is the calibration of the quadrature of J with a = G (exact value 1)."""
import sys, numpy as np
from scipy.special import wofz, gamma, gammaln
from scipy.interpolate import CubicSpline

def radial1(a, b): return (1-1j*b*.5*np.sqrt(np.pi/a)*wofz(-b/2/np.sqrt(a)))/2/a     # int_0^oo r exp(-a r^2 - i b r) dr

def Jfun(g, v, k, ng):
    n = 2; r = np.exp(v); dv = v[1]-v[0]; y, wy = np.polynomial.legendre.leggauss(ng); y = (y+1)/2; wy = wy/2; kap = (n-k)/2; c = np.pi**kap/gamma(kap)
    Xx = 1+(y/(1-y))**2; wX = 2*y/(1-y)**3*wy; w = (Xx**(kap-1)-Xx**(k/2-1))/(Xx+1); out = np.zeros(len(g))
    for i in range(len(g)):
        cs = CubicSpline(v, g[i])
        for s, ws in zip(y**4, 4*y**3*wy):
            z = v+.5*np.log(s); sh = np.where(z > v[0], cs(np.maximum(z, v[0])), g[i, 0]); out[i] += c*ws*s**(kap-1)*((g[i]*np.conj(sh)).real*r**n).sum()*dv
        out[i] += c*sum(wx*ww*(np.abs(g[i])**(x+1)*r**n).sum()*dv for x, wx, ww in zip(Xx, wX, w))
    return out

def run(k, Ff, M, nr, vmax, ng, nd=24):
    n = 2; p, q = n/(n-k), n/k; om = 2*np.pi; kap = (n-k)/2; m0 = .5*np.pi**(-kap)*gamma(kap); AG = .5*np.pi**(-k/2)*gamma(k/2); JG = k/n*AG
    ph = np.arange(M)*2*np.pi/M; F = Ff(ph); F = F*(om/((np.abs(F)**p).sum()*2*np.pi/M))**(1/p); N = np.abs(F)**(-1/(n-k)); u = F/np.abs(F)
    m = np.fft.fftfreq(M, 1/M); l = np.abs(m); gm = (-1j)**(l % 4)*np.exp((n/2-k)*np.log(np.pi)+gammaln((k+l)/2)-gammaln((n-k+l)/2)); Fh = np.fft.ifft(np.fft.fft(F)*gm)[::M//nd]
    v = np.linspace(-9, vmax, nr); r = np.exp(v); dv = v[1]-v[0]; g = np.empty((nd, nr), complex); dW = 2*np.pi/nd
    for i in range(nd):
        C = np.cos(ph-ph[i*(M//nd)])
        for lo in range(0, nr, 50): g[i, lo:lo+50] = radial1(np.pi*N**2, 2*np.pi*r[lo:lo+50, None]*C[None, :])@u*2*np.pi/M
    A = (g*r**k).sum(1)*dv+g[:, 0]*r[0]**k/k-.5*dv*g[:, 0]*r[0]**k
    Q2 = [(np.abs(g)**Q*r**n).sum()*dv*dW*Q**(n/2) for Q in (2, 2.5, 3, 4, 6)]; J = Jfun(g, v, k, ng); cal = Jfun(np.exp(-np.pi*r**2)[None, :]+0j, v, k, ng)[0]/JG; pl = []
    for s in (.8, .4, .1):
        z = v+.5*np.log(s); pl.append(sum(((h*np.conj(np.where(z > v[0], CubicSpline(v, h)(np.maximum(z, v[0])), h[0])))*r**n).sum()*dv*dW for h in g)*(1+s)**(n/2))
    print('  calibration %.6f | error of (2) %.1e | Q^(n/2) int|g|^Q: %s | (1+s)^(n/2) int g conj g(sqrt s .): %s | min quotient in (3) %.5f | int_S J/(omega J[G]) %.5f | int_S|F^|^q / bound %.5f'
          % (cal, np.abs(A/m0-Fh).max()/np.abs(Fh).max(), ' '.join('%.5f' % x for x in Q2), ' '.join('%.5f%+.0ei' % (x.real, x.imag) for x in pl), (J/(JG*(np.abs(A)/AG)**q)).min(), J.sum()*dW/om/JG, (np.abs(A)**q).sum()*dW/om/AG**q), flush=True)

F1 = lambda t: np.exp(.8*np.cos(t)+.5*np.sin(2*t)+1j*(.9*np.sin(t)+.4*np.cos(3*t)))
for k in (.7, .3):
    F2 = lambda t: (1+1.5*np.exp(-6*np.sin(t)**2)+.8*np.exp(-9*np.cos(t-.6)**2))**(2-k)+0j
    F3 = lambda t: (1+1.5*np.cos(t)**2)**(-(2-k)/2)+0j
    for name, f in (('complex, no symmetry', F1), ('even, not convex', F2), ('ellipse', F3)):
        print('n=2 k=%g %s' % (k, name))
        for M, nr, vmax, ng in ((1536, 700, 3.0, 40), (3072, 1400, 3.7, 80)): run(k, f, M, nr, vmax, ng)
