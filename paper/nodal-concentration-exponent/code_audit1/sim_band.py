# Curated by Paata Ivanisvili
"""Paper audit 1: simulation for Theorem 2 and Remark 6.5 (evidence only).  Number of nodal domains N+1 of f and of f+xi, where xi enlarges the
variance of the modes |m| >= n cos(rho) about the north pole by the factor 1+b, b = A2/rho.  Grid: nlat x nlon points, 4-neighbour labelling of the
two sign sets with periodic longitude and with each pole as one point.  Prints the relative drop of the mean (Section 6.3: close to sin(rho) for large A2) and entropy/(rho n)."""
import numpy as np, sys
from scipy.ndimage import label
from scipy.special import gammaln
rng = np.random.default_rng(87)
n = int(sys.argv[1]); samples = int(sys.argv[2]); nlat, nlon = 12*n//2+1, 12*n
lat = np.linspace(-np.pi/2, np.pi/2, nlat+2)[1:-1]; x, c = np.sin(lat), np.cos(lat); P = np.zeros((n+1, nlat))
for m in range(n+1):
    lg = .5*(gammaln(2*m+2)-2*gammaln(m+1)-np.log(2*n+1))-m*np.log(2)+m*np.log(c); p0 = np.ones(nlat); p1 = np.sqrt(2*m+3)*x
    if m == n: p1 = p0
    for j in range(m+2, n+1):
        A = np.sqrt((4*j*j-1)/(j*j-m*m)); B = np.sqrt(((j-1)**2-m*m)/(4*(j-1)**2-1)); p0, p1 = p1, A*(x*p1-B*p0)
        q = np.maximum(np.abs(p1), 1); p0, p1, lg = p0/q, p1/q, lg+np.log(q)
    P[m] = p1*np.exp(lg)
print("n = %d: sum of squares of the modes, max error %.1e" % (n, abs(P[0]**2+2*(P[1:]**2).sum(0)-1).max()))
def count(f):
    tot = 0; pole = [np.sign(f[0].mean()), np.sign(f[-1].mean())]
    for s in (1, -1):
        L, k = label(f*s > 0); par = np.arange(k+1)
        def find(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        pairs = [(a, b) for a, b in zip(L[:, 0], L[:, -1]) if a and b]
        for row, pl in ((L[0], pole[0]), (L[-1], pole[1])):
            if pl == s: u = row[row > 0]; pairs += [(u[0], v) for v in u[1:]] if len(u) else []
        for a, b in pairs:
            a, b = find(a), find(b)
            if a != b: par[a] = b
        tot += len({find(a) for a in range(1, k+1)})
    return tot
mm = np.arange(n+1)
def run(sd):
    r = []
    for _ in range(samples):
        z = (rng.standard_normal(n+1)+1j*rng.standard_normal(n+1))/np.sqrt(2)*sd; z[0] = rng.standard_normal()*sd[0]
        F = np.zeros((nlat, nlon//2+1), complex); F[:, :n+1] = (P*z[:, None]).T; F[:, 0] = P[0]*z[0].real; r.append(count(np.fft.irfft(F, nlon, axis=1)*nlon))
    r = np.array(r, float)-1; return r.mean()/n**2, r.std(ddof=1)/np.sqrt(samples)/n**2
a0, e0 = run(np.ones(n+1)); print("E N/n^2 = %.4f +- %.4f" % (a0, e0), flush=True)
for rho in (.2, .3, .4):
    for A2 in (6., 20., 60.):
        b = A2/rho; Bm = mm >= n*np.cos(rho); d = 2*Bm.sum(); a1, e1 = run(np.where(Bm, np.sqrt(1+b), 1.)); print("rho = %.1f, sin(rho) = %.3f, A^2 = %2.0f: relative drop %.3f +- %.3f, entropy/(rho n) = %.2f" % (rho, np.sin(rho), A2, 1-a1/a0, np.hypot(e0, e1)/a0, d/2*(b-np.log1p(b))/(rho*n)), flush=True)
