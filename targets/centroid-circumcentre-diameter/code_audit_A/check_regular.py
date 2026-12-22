# Curated by Paata Ivanisvili
# The tightest place outside Lemma A: regular triangle, v orthogonal to its plane. P and inf N by plain quadrature (no intervals), and a third way for N: the triangle conv{0,A_1,B} is
# integrated with explicit vectors.  usage: python3 check_regular.py own_table.npz
import sys, numpy as np
M = np.load(sys.argv[1])['M'][0]; kap = (np.arange(3601)-600)/1000.; c3 = .597082517059
p = np.array([[np.cos(t), np.sin(t), 0] for t in (0, 2*np.pi/3, 4*np.pi/3)]); v = np.array([0, 0, 1.])
m = (p[0]+p[1])/2; rho = np.linalg.norm(p[0]-p[1])/2; e = (p[0]-p[1])/2/rho; z0 = -m/rho; u = np.cross(e, v); u *= np.sign(u@z0); A1 = (p[2]-m)/rho/np.sqrt(3); A1 -= (A1@e)*e
x, w = np.polynomial.legendre.leggauss(400)
def mass(k): H = k+np.sqrt(1+k*k); t = (x+1)*np.pi/4; r = H*np.sin(t)**2; return (w*np.pi/4*2*H*np.sin(t)*np.cos(t)*2*r*np.sqrt(np.maximum(1+2*k*r-r*r, 0))).sum()
def E(f): o = np.cos(f)*v+np.sin(f)*u; return max(o@v, 0)*np.interp(z0@o, kap, M)-c3
f = np.linspace(-np.pi/2, np.pi/2, 20001); Ev = np.array([E(t) for t in f]); W = Ev >= 0; ms = np.array([mass(b) for b in np.linspace(-1, 1, 401)]); m_ = np.interp(z0@u*np.sin(f), np.linspace(-1, 1, 401), ms); h = f[1]-f[0]
P = (m_*Ev)[W].sum()*h; best = 9
for i in np.flatnonzero(W)[::50]:
    B = np.sqrt(m_[i])*np.array([np.cos(f[i]), np.sin(f[i])]); A = np.array([A1@v, A1@u]); D = np.c_[np.cos(f), np.sin(f)]; n = np.array([(A-B)[1], -(A-B)[0]]); r = (n@B)/(D@n); ok = ~W & (f > f[i]) & (f <= np.arctan2(A[1], A[0])); best = min(best, -(r[ok]**2*Ev[ok]).sum()*h)
print('regular triangle: b = %.5f, |A_1| = %.5f, W = [%.4f, %.4f], P = %.5f, inf N = %.5f, P/N = %.4f' % (np.linalg.norm(z0), np.linalg.norm(A1), f[W].min(), f[W].max(), P, best, P/best))
