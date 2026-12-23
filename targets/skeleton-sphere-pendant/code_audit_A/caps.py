# Theorem 2 on spherical caps with a boundary sink, both sides of the area 3 pi (Section 7), without conformal-map formulas of the report:
# v is evaluated from (4.1): v0(z) = k int N(z,e) rho4 dA(e) - k|D| N(z,s0) by polar quadrature for the cap Phi(z) = c z, and compared with
# the closed form; then the gradient field is searched for zeros by winding numbers on a grid of cells.
import numpy as np
def closed(c, z): return -.5*np.log(1+c**2*abs(z)**2)+2*c**2/(1+c**2)*np.log(abs(z-1))
def grad(c, z):   # 2 d_z of the closed form
    return -c**2*z.conjugate()/(1+c**2*abs(z)**2)+2*c**2/(1+c**2)/(z-1)
x, w = np.polynomial.legendre.leggauss(200); r = (x+1)/2; th = 2*np.pi*(np.arange(600)+.5)/600
E = r[:, None]*np.exp(1j*th); W = (w/2*r)[:, None]*2*np.pi/600
def quad(c, z):
    rho = 4*c**2/(1+c**2*abs(E)**2)**2; k = .5
    # radial part of the log potential by Newton's theorem to avoid the log singularity: int log|z-e| f(|e|) = 2 pi int f(s) max(log|z|,log s) s ds
    f = 4*c**2/(1+c**2*r**2)**2; I1 = 2*np.pi*(w/2*r*f*np.maximum(np.log(abs(z)), np.log(r))).sum()
    I2 = (np.log(abs(1-z*E.conj()))*rho*W).sum(); D = (rho*W).sum()
    I3 = ((abs(z)**2+abs(E)**2)*rho*W).sum()/(4*np.pi)
    N1 = -(2*np.log(abs(z-1)))/(2*np.pi)+(abs(z)**2+1)/(4*np.pi)
    return k*(-(I1+I2)/(2*np.pi)+I3)-k*D*N1
for c2 in (0.5, 1.0, 2.0, 2.9, 3.1, 4.0, 9.0):
    c = np.sqrt(c2); zs = [0.3+.2j, -.5+.1j, .7j, -.8, .2]
    d = np.array([quad(c, z)-closed(c, z) for z in zs])
    n = 400; g = np.linspace(-1, 1, n+1)+1e-4*np.pi; X, Y = np.meshgrid(g, g); Z = X+1j*Y; G = grad(c, Z); a = np.angle(G)
    dif = lambda p, q: (q-p+np.pi) % (2*np.pi)-np.pi
    wn = dif(a[:-1, :-1], a[:-1, 1:])+dif(a[:-1, 1:], a[1:, 1:])+dif(a[1:, 1:], a[1:, :-1])+dif(a[1:, :-1], a[:-1, :-1])
    wn = np.rint(wn/(2*np.pi)); C = Z[:-1, :-1]+(1+1j)/n; inside = abs(C) < .985
    pts = [(complex(np.round(C[i, j], 3)), int(wn[i, j])) for i, j in zip(*np.nonzero(wn*inside))]
    print("c^2=%.2f area/pi=%.3f  spread of (quadrature - closed form)=%.1e  zeros of the gradient in the disc: %s  predicted: %s" % (c2, 4*c2/(1+c2), np.ptp(d), pts, round(-2/(c2-1), 4) if c2 > 3 else None))
