# Independent test of Theorem 1 and Lemma 1 by direct quadrature of rho (the holomorphic disc f is not used for lambda and M).
# If the area (with multiplicity) is at most half of the sphere, psi omits an open set, so after a rotation of the sphere psi is
# bounded.  Therefore: random bounded psi = g1/g0, scaled so that lambda = (1/pi) int rho is the target, then a random rotation
# in SU(2) applied to (g0, g1); after the rotation psi has poles in the disc in many samples.
import numpy as np, sys
from numpy.polynomial import polynomial as Po
from scipy.optimize import brentq
NR, NA = 160, 512
x, w = np.polynomial.legendre.leggauss(NR); r = (x+1)/2; th = 2*np.pi*np.arange(NA)/NA
Z = r[:, None]*np.exp(1j*th); W = (w/2*r)[:, None]*2*np.pi/NA
nt = 8192; E = np.exp(2j*np.pi*np.arange(nt)/nt)
def integrals(g0, g1):
    a, b = Po.polyval(Z, g0), Po.polyval(Z, g1); da, db = Po.polyval(Z, Po.polyder(g0)), Po.polyval(Z, Po.polyder(g1))
    rho = np.abs(a*db-b*da)**2/(np.abs(a)**2+np.abs(b)**2)**2
    return (rho*W).sum()/np.pi, ((1/Z+Z.conj())*rho*W).sum()/np.pi
def boundary_lambda(g0, g1):            # Green: (1/4 pi) int d_r log(|g0|^2+|g1|^2), valid without common zeros
    a, b = Po.polyval(E, g0), Po.polyval(E, g1); da, db = Po.polyval(E, Po.polyder(g0)), Po.polyval(E, Po.polyder(g1))
    return (np.real(E*(da*a.conj()+db*b.conj()))/(np.abs(a)**2+np.abs(b)**2)).mean()
def Pval(g0, g1):                       # 1-P = exp(L(0) - mean of L over the circle), L = log(|g0|^2+|g1|^2)
    L = np.log(np.abs(Po.polyval(E, g0))**2+np.abs(Po.polyval(E, g1))**2)
    return 1-(abs(g0[0])**2+abs(g1[0])**2)*np.exp(-L.mean())
delta = lambda P: 2-np.sqrt(1-2*P)-np.sqrt((1+P)/(1-P))
def scaled(g0, g1, target):             # g0 without zeros in the closed disc: lambda(c) = 0 at c = 0 and is continuous
    f = lambda t: boundary_lambda(g0, np.exp(t)*g1)-target
    ts = np.linspace(-9, 4, 53); v = [f(t) for t in ts]
    for i in range(52):
        if v[i] < 0 <= v[i+1]: return np.exp(brentq(f, ts[i], ts[i+1], xtol=1e-13))*(1-1e-12)
    return None
def rotate(g0, g1, rng):
    q = rng.normal(size=4); q /= np.linalg.norm(q); al, be = q[0]+1j*q[1], q[2]+1j*q[3]
    n = max(len(g0), len(g1)); a, b = np.pad(g0, (0, n-len(g0))).astype(complex), np.pad(g1, (0, n-len(g1))).astype(complex)
    return al*a+be*b, -np.conj(be)*a+np.conj(al)*b
if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    worst = 0; mn = 9; cnt = poles = skipped = 0; rot = 0
    for it in range(n):
        d0, d1 = rng.integers(0, 4), rng.integers(1, 7)
        g0 = np.array([1.0+0j])
        for _ in range(d0): g0 = Po.polymul(g0, [1, -rng.uniform(0, .85)*np.exp(2j*np.pi*rng.random())])
        g1 = (rng.normal(size=d1+1)+1j*rng.normal(size=d1+1))*rng.uniform(0.2, 1)**np.arange(d1+1)
        t = 0.5 if rng.random() < .6 else rng.uniform(0.02, 0.5)
        c = scaled(g0, g1, t)
        if c is None: continue
        l0, M0 = integrals(g0, c*g1); h0, h1 = rotate(g0, c*g1, rng); l, M = integrals(h0, h1); P = Pval(h0, h1)
        if abs(t-l) > 1e-6: skipped += 1; continue      # not resolved by the quadrature
        cnt += 1; poles += np.any(np.abs(Po.polyroots(h0)) < 1); rot = max(rot, abs(M-M0), abs(P-Pval(g0, c*g1)))
        worst = max(worst, abs(M)/(2*l)); mn = min(mn, 2*l-abs(M)-delta(min(P, 0.5)))
        assert P <= l+1e-6 and abs(M) < 2*l, (l, M, P)
    print("samples", cnt, "(not resolved:", skipped, ") with a pole of psi in the disc:", poles, " max |M|/(2 pi lambda) =", worst,
          " min of (2 lambda-|M|/pi) - delta(P) =", mn, " rotation invariance error", rot)
