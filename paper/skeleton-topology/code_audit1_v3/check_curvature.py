"""Audit 1 of version 3: numerical check of the optional Proposition 2.7 (metrics of nonpositive curvature), evidence only.
Sink s0 = 1, point zeta = 0.  For p >= 0 on the disk
   slope := -d/dt v(t) at t = 0 = (1/pi) int (2 - Re(1/w + conj w)) p dA,
and the claim is
   slope = p(0)/2 + (1/(4 pi)) int log(1/|w|) (1-|w|^2)/|1-w|^2 * Lap(|1-w|^4 p) dA >= p(0)/2   if |1-w|^4 p is subharmonic.
Test densities: p = prod |w-c_j|^(2 a_j) exp(2 b |w|^2 + 2 Re f), a_j > 0, b >= 0, f a polynomial (curvature <= 0, cone points of
angle > 2 pi), and as a control the spherical caps p = (1+k|w|^2)^(-2), for which the bound fails for large k."""
import numpy as np
rng = np.random.default_rng(5)
n = 400; x, wx = np.polynomial.legendre.leggauss(n); r = (x+1)/2; wr = wx/2
M = 2048; th = 2*np.pi*(np.arange(M)+.5)/M; W = r[:, None]*np.exp(1j*th); dA = r[:, None]*wr[:, None]*2*np.pi/M
ker = 2-(1/W+np.conj(W)).real; gr = np.log(1/abs(W))*(1-abs(W)**2)/abs(1-W)**2
worst = 9e9; err = 0; rows = []
for trial in range(60):
    k = int(rng.integers(0, 5)); c = np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k)); a = rng.uniform(.05, 1.5, k)
    b = rng.choice([0, 1, 4])*rng.random(); f = (rng.standard_normal(4)+1j*rng.standard_normal(4))*rng.choice([.3, 1, 2])/np.arange(1, 5)
    u = b*abs(W)**2+sum(f[m]*W**(m+1) for m in range(4)).real; dm = 2*b*np.conj(W)+sum((m+1)*f[m]*W**m for m in range(4)); p0 = 1.0
    for cj, aj in zip(c, a): u = u+aj*np.log(abs(W-cj)); dm = dm+aj/(W-cj); p0 *= abs(cj)**(2*aj)
    p = np.exp(2*u); dm = dm-2/(1-W)                      # dm = 2 d_w log(|1-w|^2 e^u)
    lapM = abs(1-W)**4*p*(2*4*b+4*abs(dm)**2)             # Lap e^{2m} = e^{2m}(2 Lap m + 4|grad m|^2)
    tot = np.sum(p*dA); slope = np.sum(ker*p*dA)/np.pi; rhs = p0/2+np.sum(gr*lapM*dA)/4/np.pi
    err = max(err, abs(slope-rhs)/slope); worst = min(worst, slope/(p0/2))
    assert slope > p0/2
print("60 random densities of nonpositive curvature: min slope/(p(0)/2) = %.3f (>= 1), max relative error of the identity %.1e" % (worst, err))
# densities close to the extremal one p = |1-w|^(-4): the bound p(0)/2 is approached
for e in (.1, .03, .01):
    p = abs(1-W)**(-2.0*(2-4*e)); print("p = |1-w|^(-4+8e), e = %.2f (still integrable only for e > 1/4 on the disk; truncated by the grid): slope %.4f" % (e, np.sum(ker*p*dA)/np.pi)) if False else None
for k in (.5, 1, 3, 10, 30):
    p = (1+k*abs(W)**2)**-2.0
    # evaluate at the point zeta0 = -t0 by the automorphism T(w) = (w - t0)/(1 - t0 w), which fixes the sink 1
    best = 9e9
    for t0 in np.linspace(0, .95, 20):
        T = (W-t0)/(1-t0*W); dT = (1-t0**2)/abs(1-t0*W)**2; q = dT**2/(1+k*abs(T)**2)**2
        best = min(best, np.sum(ker*q*dA)/np.pi/(.5*(1-t0**2)**2/(1+k*t0**2)**2))
    print("control, spherical cap k = %-4s: min over 20 points of slope/(density/2) = %.3f" % (k, best))
