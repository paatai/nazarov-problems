# Curated by Paata Ivanisvili
# Audit of constructor_A3.md, Section 2, and of its input. Own programs.
# (i)   the multipliers of the kernel B^R by direct integration of the kernel, against tau Im k_l(tau) (one constant for all l, tau);
# (ii)  Lemma 1, (alpha), (beta) for pairs that are NOT good;
# (iii) repair for the exceptional pairs: the null form N = L_x(R lambda), lambda antisymmetric with compact support in the shapes.
import numpy as np, mpmath as mp
from scipy.special import eval_gegenbauer, eval_legendre
mp.mp.dps = 20
def kl(l, t, s, d):
    z = mp.mpc(l, t)/2; zb = mp.conj(z)
    return mp.exp(mp.loggamma(z+mp.mpf(s)/2)+mp.loggamma(zb-mp.mpf(1)/2)-mp.loggamma(z+mp.mpf(d+1)/2)-mp.loggamma(zb+mp.mpf(d-s)/2))
def Pl(l, d, c):
    if d == 3: return eval_legendre(l, c)
    return eval_gegenbauer(l, d/2-1, c)/eval_gegenbauer(l, d/2-1, 1.0)
g, w = np.polynomial.legendre.leggauss(80)
def quad(a, b): return (b-a)/2*g+(b+a)/2, w*(b-a)/2
def direct(l, tau, s, d):
    # int int beta(t,c) P_l(c) (1-c^2)^{(d-3)/2} cos(tau t) dc dt, t = log(p/q), pq = 1. c = cos th; polar coordinates (t,th) = rho(cos,sin) near 0
    def f(t, th):
        P, Q = np.exp(t), np.exp(-t); c = np.cos(th); R = 4*np.sinh(t/2)**2+4*np.sin(th/2)**2; H = (s+1)/2
        # K(y-x).K(y-z) = p^-(s+1) r^-(s+1) (P - pq c). The terms with Q^-H are of size 1 for large t and cancel up to e^-t:
        # they are combined with expm1/log1p, otherwise all digits are lost for t > 15
        far = P**(1-H)*np.expm1((1-H)*np.log1p((Q-2*c)/P)) if np.min(t) >= 1 else R**(1-H)-P**(1-H)
        B = P**-H*(R**(1-H)-Q**(1-H)+(s-1)*R**-H*(P-c))+Q**-H*(far+(s-1)*R**-H*(Q-c))
        return B*Pl(l, d, c)*np.sin(th)**(d-2)*np.cos(tau*t)
    tot = 0
    for a, b in ((0, np.pi/4), (np.pi/4, np.pi/2)):      # disc rho < 1
        ph, wp = quad(a, b)
        for r0, r1 in ((0, .05), (.05, .3), (.3, 1)):
            q = 3.0; x, wx = quad(r0**(1/q), r1**(1/q)); rho = x**q; jac = q*x**(q-1)*wx
            tot += np.einsum('ij,i,j->', f(np.outer(rho, np.cos(ph)), np.outer(rho, np.sin(ph))), jac*rho, wp)
    for t0, t1 in ((0, .5), (.5, 1)):                    # t < 1 outside the disc
        t, wt = quad(t0, t1); lo = np.sqrt(np.maximum(1-t*t, 0)); x = (g+1)/2
        th = lo[:, None]+(np.pi-lo[:, None])*x[None]; tot += np.einsum('ij,i,ij->', f(t[:, None]*np.ones_like(th), th), wt, (np.pi-lo[:, None])*w[None]/2)
    for t0, t1 in ((1, 3), (3, 7), (7, 14), (14, 40)):
        t, wt = quad(t0, t1); th, wh = quad(0, np.pi); tot += np.einsum('ij,i,j->', f(t[:, None]*np.ones((1, 80)), np.ones((80, 1))*th[None]), wt, wh)
    return 2*tot
for s, d in ((2.0, 3), (1.5, 3), (2.5, 4), (3.5, 5)):
    tab = [[(direct(l, tau, s, d), float(tau*mp.im(kl(l, tau, s, d)))) for tau in (.3, 1., 2.7, 6.)] for l in (0, 1, 2, 3, 6)]
    c0 = tab[1][1][0]/tab[1][1][1]
    print('(i) s=%.1f d=%d: constant %.7f (from l=1, tau=1); largest |direct - constant*formula| over l in {0,1,2,3,6}, tau in {.3,1,2.7,6}: %.1e; largest and smallest value of the multiplier there: %.3f, %.2e; all ratios within %.1e' % (s, d, c0,
          max(abs(x-c0*y) for r in tab for x, y in r), max(x for r in tab for x, y in r), min(x for r in tab for x, y in r), max(abs(x/y/c0-1) for r in tab for x, y in r)))
for s, d in ((6, 12), (10, 20), (25, 50), (13, 60), (30, 52)):
    B = lambda l, t: float(t*mp.im(kl(l, t, s, d))/abs(kl(l, t, s, d)))          # sign and size relative to |k_l|
    ts = [10**(j/8) for j in range(-16, 33)]
    neg = [l for l in range(0, 80) if min(B(l, t) for t in ts) < 0]; k = d+1-s
    lim = [float(mp.im(mp.log(kl(l, mp.mpf(10)**5, s, d)))*2*10**5/(k*(s+1))) for l in (0, 1, 2, 5)]
    print('(ii) s=%d d=%d: degrees l<80 with a negative value: %s;  Im log k_l * 2 tau/((d+1-s)(s+1)) at tau=1e5, l=0,1,2,5: %s' % (s, d, neg, np.round(lim, 5)))
# (iii)
def shape(P, Q, R):
    S = P+Q+R; A = np.sqrt(np.maximum(2*P*Q+2*Q*R+2*R*P-P*P-Q*Q-R*R, 0))/4; r = 4*np.sqrt(3)*A/S
    x = (r-.35)/.6; bump = np.where((x > 0) & (x < 1), np.exp(-1/np.maximum(x*(1-x), 1e-9)), 0)
    return A, (P-Q)*(Q-R)*(P-R)/S**3*bump        # > 0 for P > Q > R, antisymmetric, compact support in the interior of the space of shapes
def Rlam(P, Q, R, s):
    A, l = shape(P, Q, R); return np.where(l != 0, R*np.maximum(A, 1e-30)**(-s-1)*l, 0)
def Lx(f, P, Q, R, h=1e-5):                      # derivative in log(p/q) at fixed pq and angle
    C = P+Q-R; F = lambda e: f(P*np.exp(e), Q*np.exp(-e), P*np.exp(e)+Q*np.exp(-e)-C); return (F(h)-F(-h))/(2*h)
rng = np.random.default_rng(2); v = rng.random((3, 400))+.6; f = lambda P, Q, R: Rlam(P, Q, R, 2.5)
P, Q, R = v; N1, N2, N3 = Lx(f, P, Q, R), Lx(f, P, R, Q), Lx(f, Q, R, P)
print('(iii) null form: max|sum over vertices| = %.1e, max of one term = %.1e' % (abs(N1+N2+N3).max(), abs(N1).max()))
def nl(l, tau, s, d):
    t, wt = quad(0, 1.6); th, wh = quad(0.15, np.pi-.15); T, H = np.meshgrid(t, th, indexing='ij'); c = np.cos(H)
    F = Rlam(np.exp(T), np.exp(-T), 2*np.cosh(T)-2*c, s); return 2*tau*np.einsum('ij,i,j->', F*np.sin(tau*T)*Pl(l, d, c)*np.sin(H)**(d-2), wt, wh)
def sdval(d):
    G = lambda s: mp.digamma(s/2)+mp.digamma((d-s)/mp.mpf(2))-mp.digamma(mp.mpf(3)/2)-mp.digamma((d+1)/mp.mpf(2)); a, b = mp.mpf(3), mp.mpf(d)/2
    for _ in range(70):
        m = (a+b)/2; a, b = (m, b) if G(m) <= 0 else (a, m)
    return a
for d in (12, 52, 60):
    s = float(d-sdval(d)); norm = nl(0, 1e-3, s, d)/1e-6
    bR = lambda l, t: float(t*mp.im(kl(l, t, s, d))); sg = np.sign(bR(1, 1.0)); ts = [10**(j/6) for j in range(-15, 10)]; best = None
    ratio = max(-nl(l, t, s, d)/norm/abs(bR(l, t)) for l in range(0, 14) for t in ts if nl(l, t, s, d) < 0)
    eps = .5/ratio; mn = min((sg*bR(0, t)+eps*nl(0, t, s, d)/norm)/min(t*t, t**-(d+1-s)) for t in ts); mR = min(sg*bR(0, t)/min(t*t, t**-(d+1-s)) for t in ts)
    print('(iii) d=%d s=d-s_d=%.5f: n_0(tau)/tau^2 at 0 = %.3e (> 0); b_0/min(tau^2,..): without N %.2e, with eps N %.2e; l=0..13 all >= b_l/2: %s' % (d, s, norm, mR, mn,
          all(sg*bR(l, t)+eps*nl(l, t, s, d)/norm >= .499*sg*bR(l, t) for l in range(14) for t in ts)))
