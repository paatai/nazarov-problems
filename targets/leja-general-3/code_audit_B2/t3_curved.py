# Curated by Paata Ivanisvili
# Own test for Part 2 (curved edges): identity (6.6) with q_z = -(d/ds)^2 log|gamma(s)-X| and Lemma 6 at curved corners with exact kernels.
# Gamma = image of a star of rays under m(u) = u/(1+beta u): circular arcs that meet at 0 (and at 1/beta) with the angles of the star.
import numpy as np
from scipy.integrate import quad
import warnings; warnings.filterwarnings('ignore')
exec(open('t1_star.py').read().split("pi = np.pi")[0].split("def A0")[0])            # star(), chi()
pi = np.pi; beta = 0.9*np.exp(0.8j); m = lambda u: u/(1+beta*u); dm = lambda u: 1/(1+beta*u)**2
def test(name, th, iz, r0):
    ks, P = star(th); k = len(th); e = [np.exp(1j*t) for t in th]; z = m(r0*e[iz]); d = abs(z); T = dm(r0*e[iz])*e[iz]; J0 = abs(T); g1 = T/J0
    # curvature term: gamma'' for arclength; gamma(r) = m(r e), gamma_r = m' e, gamma_rr = m'' e^2
    grr = -2*beta/(1+beta*r0*e[iz])**3*e[iz]**2; g2 = (grr-g1*(grr*np.conj(g1)).real)/J0**2
    q = lambda X: (g1*g1/(z-X)**2-g2/(z-X)).real
    mn = min([(th[(i+1) % k]-th[i]) % (2*pi) or 2*pi for i in range(k)]+[pi/2]); CS = .04*np.sin(min(mn, pi/2)); cd = CS*d
    ch = lambda X: chi(abs(X-z)/d, CS); X_ = lambda r, j: m(r*e[j])
    Rq = lambda r, j: ((ch(X_(r, j))*q(X_(r, j)) if abs(X_(r, j)-z) > cd/2 else 0.0) if j == iz else q(X_(r, j)))
    p = 2.5+max(ks); m1 = max(3, p); F = lambda x: x**m1/(1+x*x)**((m1+p)/2)
    RS = lambda r, j: F(abs(X_(r, j))/d)*ch(X_(r, j))/d**2 if j == iz else 0.0
    rr = [r0-1.02*cd/J0, r0-cd/J0/2, r0, r0+cd/J0/2, r0+1.02*cd/J0]
    def A0(R, w, i):
        Rw = R(w, i); f = lambda h: (R(w+h, i)-Rw)*P(w, i, w+h, i)+(R(w-h, i)-Rw)*P(w, i, w-h, i)
        M = w/2; pts = sorted({abs(x-w) for x in rr if 1e-9 < abs(x-w) < M} | {M/100, M/10}); s = quad(f, 1e-7*w, M, points=pts, limit=1000, epsabs=1e-12)[0]
        gg = lambda t, j: (R(np.exp(t), j)-Rw)*P(w, i, np.exp(t), j)*np.exp(t)
        for lo, hi, j in [(-60, np.log(w/2), i), (np.log(1.5*w), 60, i)]+[(-60, 60, j) for j in range(k) if j != i]:
            Q = [lo]+sorted({x for x in [np.log(w), 0.]+[np.log(x) for x in rr] if lo < x < hi})+[hi]
            s += sum(quad(gg, a, b, args=(j,), limit=400, epsabs=1e-13)[0] for a, b in zip(Q[:-1], Q[1:]))
        return s/abs(dm(w*e[i]))
    e1 = hi = 0; lo = 0; mq = 0; n = 0
    for i in range(k):
        for fac in (.01, .1, .5, .8, 1-4*cd/J0/r0, 1+4*cd/J0/r0, 1.4, 3, 10):
            w = r0*fac; Jw = abs(dm(w*e[i])); Pz = P(w, i, r0, iz)/Jw/J0
            if Pz == 0: continue
            dens = lambda r: (1-ch(X_(r, iz)))*P(w, i, r, iz)/Jw                                # density times ds = |m'| dr
            def U(s):                                                                        # potential at arclength s from z
                r = r0+s/J0; 
                for _ in range(20):
                    L = quad(lambda x: abs(dm(x*e[iz])), r0, r, epsabs=1e-15)[0]; r -= (L-s)/abs(dm(r*e[iz]))
                return quad(lambda x: np.log(abs(X_(r, iz)-X_(x, iz)))*dens(x), rr[0], rr[-1], points=sorted({r, *rr[1:4]}), limit=2000, epsabs=1e-15)[0]
            h = cd/8; Us = [U(j*h) for j in (-2, -1, 0, 1, 2)]; U2 = (-Us[0]+16*Us[1]-30*Us[2]+16*Us[3]-Us[4])/(12*h*h)
            a = A0(Rq, w, i); b = A0(RS, w, i)
            if Pz*d*d > 1e-4*min(1, (r0/w)**2): e1 = max(e1, abs(a-U2)/(Pz/cd)); mq = max(mq, abs(a)*cd/Pz); n += 1
            hi = max(hi, b*d/Pz); lo = min(lo, b*d/Pz)
    print(f'{name:22s} d={d:.3f} curvature*d={abs(g2)*d:.2f}: (6.6) relative error {e1:.1e} ({n} points), c_*d|A0[chi q]|/P <= {mq:.2f}, d A0[chi S]/P in [{lo:.2f},{hi:.2f}]')
for r0 in (.05, .4):
    test('T, bar', [0, pi, 1.5*pi], 0, r0); test('T, stem', [0, pi, 1.5*pi], 2, r0); test('cross', [0, pi/2, pi, 1.5*pi], 0, r0)
    test('corner 5.2 (re-entrant)', [0, 5.2], 0, r0); test('corner 0.6 (sharp)', [0, .6], 1, r0)
