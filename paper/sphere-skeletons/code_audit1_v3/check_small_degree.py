"""Curated by Paata Ivanisvili.  Direct tests of Theorem 1.13: the explicit configurations of Sections 9.3 and 9.4 and random perturbations of them.
Potential in the chart: U = sum log|z-a_i| - (N/2) log(1+|z|^2/s^2) (points at infinity omitted from the sum)."""
import numpy as np
rng = np.random.default_rng(3)
def newton(z, a, N, s2, it=60):
    for _ in range(it):
        D = 1+abs(z)**2/s2; g = (1/(z-a)).sum()-N*np.conj(z)/(s2*D); gz = -(1/(z-a)**2).sum()+N*np.conj(z)**2/(s2*s2*D*D); gb = -N/(s2*D*D)   # g = 2 U_z ; solve g + gz dz + gb conj(dz) = 0
        d = abs(gz)**2-gb**2; dz = (-g*np.conj(gz)+np.conj(g)*gb)/d; z = z+dz
        if abs(dz) < 1e-15: break
    D = 1+abs(z)**2/s2; gz = -(1/(z-a)**2).sum()+N*np.conj(z)**2/(s2*s2*D*D); gb = -N/(s2*D*D); return z, gz, gb, abs((1/(z-a)).sum()-N*np.conj(z)/(s2*D))
def flow(z, a, N, s2, sgn, stop, r0):
    v = lambda z: (lambda g: sgn*np.conj(g)/abs(g))((1/(z-a)).sum()-N*np.conj(z)/(s2+abs(z)**2))
    for _ in range(400000):
        d = abs(z-stop); i = d.argmin()
        if d[i] < r0: return i
        h = min(.01, .2*d[i]); k1 = v(z); k2 = v(z+h/2*k1); k3 = v(z+h/2*k2); k4 = v(z+h*k3); z = z+h/6*(k1+2*k2+2*k3+k4)
    return -1
def eig(gz, gb): return gb+abs(gz), gb-abs(gz), np.exp(-.5j*np.angle(gz))              # second derivatives of U: Laplacian/2 +- |2 U_zz|; e = direction of the largest
print("Section 9.3 (vertex of degree two): for the two saddles, the end points of the descending curves, and whether the inner ascending curve comes from the maximum near 0")
for N in (4, 5, 7, 12):
    B = N*(N-2)/8; b = N*np.sqrt((N-2)/6); eta = .004*N; a0 = np.roots([-B, b, -(N/2-eta), 0, 1]); y = np.sqrt(eta/(2*B)); xi = -3*b/(2*N)*y*y; ok = 0
    for pert in range(6):
        a = a0+(pert > 0)*1e-5*(rng.standard_normal(4)+1j*rng.standard_normal(4))
        if pert: a = np.concatenate([a, 1e7*(1+rng.random(N-4))*np.exp(2j*np.pi*rng.random(N-4))])
        m = newton(0j, a, N, 1.0); good = eig(*m[1:3])[0] < 0; E = []; dU = []
        for s in (1, -1):
            z, gz, gb, _ = newton(xi+1j*s*y, a, N, 1.0); l1, l2, e = eig(gz, gb); good &= l1 > 0 > l2; e = e if (e*s).imag < 0 else -e
            E.append(sorted(flow(z+t*1e-4*1j*e, a, N, 1.0, -1, a, 1e-3) for t in (1, -1))); good &= flow(z+1e-4*e, a, N, 1.0, 1, np.array([m[0]]), 1e-4) == 0
            dU.append(np.log(abs(z-a)).sum()-N/2*np.log(1+abs(z)**2))
        good &= E[0] == E[1] and E[0][0] != E[0][1]; ok += good
    print("  N=%2d: %d of 6 configurations (the exact one and 5 perturbations) have the asserted structure; |U(s+)-U(s-)| in the last one %.1e" % (N, ok, abs(dU[0]-dU[1])))
print("Section 9.4 (loop saddle): the unit circle is invariant, U is monotone on both half-circles, type of the critical point s=-1")
from numpy.polynomial import legendre as Lg, polynomial as Pl
for N in range(13, 21):
    n = (N-1)//2; m0 = N-1-2*n; c = np.array([(2*j+1) if (j-n) % 2 == 0 else 0 for j in range(n+1)], float); p = Lg.leg2poly(c); eps = .01; q = Pl.polymul(p, p); q[0] += eps; h = Pl.polyint(q); hx = h[1::2]; R = np.zeros(1)
    for k in range(len(hx)-1, -1, -1): R = Pl.polyadd(Pl.polymul(R, [.5, -.5]), [hx[k]])
    yr = Pl.polyroots(R[:n+1]); be = np.array([min((t+np.sqrt(t*t-1+0j), t-np.sqrt(t*t-1+0j)), key=abs) for t in yr.astype(complex)]); s2 = N/(n+.5)-1; a = np.concatenate([[1], be, 1/np.conj(be)])
    th = np.linspace(.02, np.pi-.02, 4001); z = np.exp(1j*th); g = (1/(z[:, None]-a[None, :])).sum(1)-N*np.conj(z)/(s2+1); rad = np.real(g*z); tan = np.real(g*1j*z); w = newton(-1+0j, a, N, s2); l = eig(w[1], w[2])
    print("  N=%d: max|dU/dr| on the circle %.1e, min dU/dtheta on (0,pi) %.2e > 0: %s, at s: radial %.4f, tangential %.3f  (limit of the radial one for eps->0: %.4f)" % (N, abs(rad).max(), tan.min(), tan.min() > 0, l[0], l[1], (n+1)*(n+2)/8-(2*n+1)*(1-(2*n+1)/(2*N))))
