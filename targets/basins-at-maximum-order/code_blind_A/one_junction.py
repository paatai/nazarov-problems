# Curated by Paata Ivanisvili
# Blind reconstruction A.  A genuine entire function with one junction (evidence only): F = parent beam + child beam + polynomial correction in z, |z| <= about 9.
# The correction is found by regularized least squares on the thin cross |xy| <= beta', so that F is close to the model of Section 5.4 there.
# Then the ascending gradient curves of U_F are followed from points on both arms of the child: they must reach the maximum p on the parent.
# The hypothesis of the proof is that the error of the correction is small compared with the drift; its size is printed.
# usage: python3 one_junction.py
import numpy as np
from scipy.special import wofz, gammaln
np.seterr(all='ignore')
cerf = lambda z: 1-np.exp(-z*z)*wofz(1j*z)
Et = lambda z: .5*(1+cerf(np.asarray(z, complex)/np.sqrt(10))); et = lambda z: np.exp(-np.asarray(z, complex)**2/10)/np.sqrt(10*np.pi)
h, n, kap, k2, eps, x0 = 2.0, 2, .30, .20, .02, 5.0                              # junction at 0; centre (maximum) of the parent at -x0
m1 = lambda z: z*cerf(z/2**.5)+np.sqrt(2/np.pi)*np.exp(-z*z/2)                      # |s| * Gaussian
par = lambda z: 1-kap*(Et(z)-.5)-k2*(Et(z+x0-2)+Et(-z-x0-2)-Et(x0-2)-Et(-x0-2))-eps*(m1(z+x0)-m1(x0+0j))    # profile of the parent
chi = lambda z: 1-k2*(Et(-1j*z-2)+Et(1j*z-2)-2*Et(-2.))-eps*(m1(-1j*z)-m1(0j))      # profile of the child
def model(z):
    """model * exp(-|z|^2/2)"""
    ze = n*(h+z*z); J = np.where(ze.real > 0, np.exp(z*z/2-abs(z)**2/2)*(1+np.exp(-np.where(ze.real > 0, ze, 0)))**(1/n), np.exp(-h-z*z/2-abs(z)**2/2)*(1+np.exp(np.where(ze.real > 0, 0, ze)))**(1/n))
    return J+np.exp(z*z/2-abs(z)**2/2)*(par(z)-1)+np.exp(-h-z*z/2-abs(z)**2/2)*(chi(z)-1)
beams = lambda z: np.exp(z*z/2-abs(z)**2/2)*par(z)+np.exp(-h-z*z/2-abs(z)**2/2)*chi(z)
K = 200; ks = np.arange(K+1); lg = .5*gammaln(ks+1)
def basis(z): z = np.atleast_1d(z).astype(complex); lz = np.log(np.where(z == 0, 1e-300, z)); return np.exp(np.outer(lz, ks)-lg-(abs(z)**2/2)[:, None])
t = np.linspace(0, 9, 700); b = .05; pts = []
for f in (-1, 0, 1):
    s = f*np.minimum(b/np.maximum(t, 1e-9), .12); pts += [t+1j*s, -t+1j*s, s+1j*t, s-1j*t]
Z = np.concatenate(pts); A = basis(Z); y = model(Z)-beams(Z)
wt = np.minimum(np.exp(abs(Z)**2/14), 25.)                                        # the error has to decay away from the junction
for lam in (1e-6, 1e-8, 1e-10):
    M = np.vstack([A*wt[:, None], lam*np.eye(K+1)]); al = np.linalg.lstsq(M, np.concatenate([y*wt, np.zeros(K+1)]), rcond=None)[0]; e = np.abs(A@al-y)
    print("regularization %.0e : max error on the cross %.1e (|z| < 2), %.1e (2 < |z| < 4), %.1e (|z| > 4); norm of the correction %.1e" % (lam, e[abs(Z) < 2].max(), e[(abs(Z) >= 2)&(abs(Z) < 4)].max(), e[abs(Z) >= 4].max(), np.linalg.norm(al)))
print("drift of the parent at the junction %.3f, of the child at y = 2, 4, 6: %.3f %.3f %.3f" % (kap*et(0).real, *[(k2*(et(v-2)-et(v+2)).real+eps) for v in (2., 4., 6.)]))
def F(z): return beams(z)+basis(z)@al
dpar = lambda z: -kap*et(z)-k2*(et(z+x0-2)-et(z+x0+2))-eps*cerf((z+x0)/2**.5)
dchi = lambda z: 1j*(k2*(et(-1j*z-2)-et(-1j*z+2))+eps*cerf(-1j*z/2**.5))
dal = al[1:]*np.sqrt(ks[1:])                                                       # (z^k/sqrt(k!))' = sqrt(k) z^{k-1}/sqrt((k-1)!)
def grad(z):
    """grad U = conj(F'/F - conj z), exact derivative"""
    z = np.atleast_1d(z).astype(complex); a, b2 = np.exp(z*z/2-abs(z)**2/2), np.exp(-h-z*z/2-abs(z)**2/2); B = basis(z)
    f = a*par(z)+b2*chi(z)+B@al; df = a*(z*par(z)+dpar(z))+b2*(-z*chi(z)+dchi(z))+B[:, :-1]@dal; return np.conj(df/f-np.conj(z))
zt = np.array([.3+.02j, -2+.01j, .01+1.7j, .02-3j]); d = 1e-5; U = lambda v: np.log(np.abs(F(v)))
print("gradient against finite differences: %.1e" % np.max(np.abs(grad(zt)-((U(zt+d)-U(zt-d))/(2*d)+1j*(U(zt+1j*d)-U(zt-1j*d))/(2*d)))))
start = np.array([1j*v for v in (1.3, 1.8, 2.5, 3.5, 5, 6.5)]+[-1j*v for v in (1.3, 1.8, 2.5, 5, 6.5)]+[.01+4j, -.01-6j, 3., 6., -1., -8.]); end = []
z = start.copy()
for it in range(40000):                                                             # Heun's method, all starting points at once
    g = grad(z); st = .06; g2 = grad(z+st*g); z = z+st*(g+g2)/2
    if np.max(np.abs(g)) < 1e-8: break
print("time %.0f, largest |grad U| at the end %.1e" % (it*st, np.max(np.abs(g)))); end = z
end = np.array(end); p = end[-1]; print("maximum found: %.4f%+.4fi, |grad U| there %.1e" % (p.real, p.imag, abs(grad(np.array([p]))[0])))
for a, e in zip(start, end): print("   start %+.2f%+.2fi  ->  %+.4f%+.4fi   U: %.3f -> %.4f   %s" % (a.real, a.imag, e.real, e.imag, np.log(abs(F(np.array([a])))[0]), np.log(abs(F(np.array([e])))[0]), "reaches the maximum of the parent" if abs(e-p) < 1e-2 else "STOPS ELSEWHERE"))
v = np.linspace(.05, 7.5, 1500); u = np.log(np.abs(F(1j*v))); print("U along the child ridge: from %.3f (y=.05) to %.3f (y=2) to %.3f (y=7.5); number of increasing steps: %d of %d" % (u[0], u[np.argmin(abs(v-2))], u[-1], np.sum(np.diff(u) > 0), len(u)-1))
