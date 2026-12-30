# Curated by Paata Ivanisvili
# Illustration, NOT used in the proof.  Theorem E on the line, Section 2:
#  (a) the arcsine law (2.3);
#  (b) Pi(x) = (1/2pi) p.v. int int f(u) theta(t) kappa, computed directly in polar coordinates, against
#      f + theta Hf + int omega(phi) [cos(phi) T(phi)/2 + sin(phi) V(phi)/2] dphi, i.e. (2.6) with Pi = int omega Re I;
#  (c) the combination cos(phi) T/2 + sin(phi) V/2 of (2.10) is >= 0 at the sampled angles (T alone is not).
# f is a sum of Poisson kernels, so F = f + iHf is explicit.  Floating point, no error bounds.
import numpy as np, time
t0 = time.time()
trapz = getattr(np, 'trapezoid', None) or np.trapz

def omega(p): return np.sqrt(2)/np.pi/np.sqrt(np.cos(2*p))
n = 4000; tau = np.cos((2*np.arange(n)+1)*np.pi/(2*n)); PH = np.arcsin(tau/np.sqrt(2))   # omega dphi = dtau/(pi sqrt(1-tau^2) cos phi)
err = 0
for u, t in ((1.0, 0.3), (-2.0, 5.0), (0.01, -1.0), (3.0, 3.0)):
    rhs = np.mean(1/(np.cos(PH)*(abs(u)*np.exp(-1j*PH)+abs(t)*np.exp(1j*PH))))
    err = max(err, abs(rhs*np.hypot(u, t)-1))
print('(a) arcsine law, largest relative error %.1e' % err)

def make(m, v, e):
    m, v, e = map(np.asarray, (m, v, e))
    F = lambda w: (1j/np.pi)*np.sum(m/(np.asarray(w)[..., None]+1j*e-v), -1)
    dF = lambda w: -(1j/np.pi)*np.sum(m/(np.asarray(w)[..., None]+1j*e-v)**2, -1)
    return F, dF

s = np.linspace(-14, 20, 3401); ds = s[1]-s[0]; r = np.exp(s)
xg, wg = np.polynomial.legendre.leggauss(16)
def panels(a, b, k):
    ed = np.linspace(a, b, k+1); h = (ed[1:]-ed[:-1])/2; c = (ed[1:]+ed[:-1])/2
    return (c[:, None]+h[:, None]*xg).ravel(), (h[:, None]*wg).ravel()
def Pi(F, x):
    f = lambda u: F(u+0j).real; th = lambda t: np.angle(F(t+0j)); tot = 0
    tv, tw = panels(0, 16, 20)                         # theta = pi/2 -+ (pi/2) e^{-tv}: graded towards pi/2
    for sg in (1, -1):
        for a, w in zip(tv, tw):
            q = np.pi/2*np.exp(-a); c = sg*np.sin(q); sn = np.cos(q)
            # kernel (t-u)/|.|^3 with u=r c, t=r sn (relative to x); pairs theta, theta+pi
            g = f(x+r*c)*th(x+r*sn)-f(x-r*c)*th(x-r*sn)
            tot += w*q*(sn-c)*np.sum(g)*ds
    return tot/(2*np.pi)
A = np.linspace(-18, 18, 3601); h = A[1]-A[0]
def formula(F, dF, x, nq=40):
    tot = 0; mc = 9.
    for tq in np.cos((2*np.arange(nq)+1)*np.pi/(2*nq)):
        p = np.arcsin(tq/np.sqrt(2)); zp = 1j*np.exp(A+1j*p); zm = 1j*np.exp(A-1j*p)
        Fp, Fm = F(x+zp), F(x+zm); Lp, Lm = dF(x+zp)*zp/Fp, dF(x+zm)*zm/Fm
        T = trapz(np.real((Fp-Fm)*(Lp-Lm)), A); V = -trapz(np.imag(np.conj(Fp)*Lp-np.conj(Fm)*Lm), A)
        mc = min(mc, 0.5*np.cos(p)*T+0.5*np.sin(p)*V); tot += (0.5*T+0.5*np.tan(p)*V)/nq
    F0 = F(x+0j); return F0.real+np.angle(F0)*F0.imag+tot, mc
worst = 0
for m, v, e in (([1.0], [0.0], [1.0]), ([1, .3, 2], [-1.0, .5, 3], [.6, .3, 1.])):
    F, dF = make(m, v, e)
    for x in (0.0, 0.7, -3.0):
        a = Pi(F, x); b, mc = formula(F, dF, x); worst = max(worst, abs(a-b))
        print('(b) x=%5.1f  Pi direct %.7f  formula %.7f   (c) minimum of the combination %.2e' % (x, a, b, mc))
print('largest difference in (b): %.1e' % worst)
import sys; print('time %.1f s' % (time.time()-t0), file=sys.stderr)
