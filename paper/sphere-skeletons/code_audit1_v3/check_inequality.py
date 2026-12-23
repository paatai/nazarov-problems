"""Curated by Paata Ivanisvili.  Tests of Proposition 8.1 and of the example in Section 13 (evidence only)."""
import numpy as np
rng = np.random.default_rng(20261222)
def grid(nr, nt): r, w = np.polynomial.legendre.leggauss(nr); R = (r+1)/2; T = 2*np.pi*(np.arange(nt)+.5)/nt; return R[:, None]*np.exp(1j*T)[None, :], (w/2*R)[:, None]*(2*np.pi/nt)*np.ones((1, nt))
def quot(num, den, G):
    Z, W = G; n, d = np.polyval(num, Z), np.polyval(den, Z); rho = abs(np.polyval(np.polyder(num), Z)*d-n*np.polyval(np.polyder(den), Z))**2/(abs(n)**2+abs(d)**2)**2
    I0 = (rho*W).sum(); return I0, abs(((1/Z+Z.conj())*rho*W).sum())/(2*I0)
G = grid(120, 256); best, cnt = 0, 0
for _ in range(6000):
    k = rng.integers(1, 5); num = (rng.standard_normal(k+1)+1j*rng.standard_normal(k+1))*rng.choice([.1, .5, 1]); den = (rng.standard_normal(k+1)+1j*rng.standard_normal(k+1))*.3; den[-1] = rng.choice([1, 2, 4]); I0, q = quot(num, den, G)
    if I0 <= np.pi/2: cnt += 1; best = max(best, q)
print("Proposition 8.1: %d random rational functions with int rho <= pi/2; largest |int(1/z+conj z)rho|/(2 int rho) = %.5f < 1" % (cnt, best))
for c2 in (1.0, 2.0, 3.0, 3.5, 5.0): c = np.sqrt(c2); print("  caps of area %.3f pi: supremum over base points of this quotient %.4f" % (4*c2/(1+c2), max(quot(np.array([c, -c*a]), np.array([-a, 1.0]), G)[1] for a in np.linspace(0, .97, 98))))
num, den = np.array([.025, .040, .112, 0]), np.array([-.070, -.037, -.966, 1.0])
for nr, nt in ((200, 1024), (400, 2048)): I0, q = quot(num, den, grid(nr, nt)); print("Section 13 example, grid %d x %d: area %.8f pi, quotient %.10f > 1" % (nr, nt, 4*I0/np.pi, q))
W = np.polysub(np.polymul(np.polyder(num), den), np.polymul(num, np.polyder(den))); t = 2*np.pi*np.arange(2000)/2000; e = np.exp(1j*t); f = np.polyval(num, e)/np.polyval(den, e)
X = np.stack([2*f.real, 2*f.imag, abs(f)**2-1])/(1+abs(f)**2); m = min((np.sqrt(((X-np.roll(X, -k, axis=1))**2).sum(0))/(2*np.sin(np.pi*k/2000))).min() for k in range(1, 1001))
print("  smallest zero of Phi' has modulus %.4f > 1; min |X(s)-X(t)|/|e^{is}-e^{it}| = %.4f > 0; the value -1 has %d preimages in the disc: Phi is injective" % (abs(np.roots(W)).min(), m, (abs(np.roots(np.polyadd(num, den))) < 1).sum()))
