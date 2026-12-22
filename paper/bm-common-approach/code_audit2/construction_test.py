# Curated by Paata Ivanisvili
# Paper audit 2, bm-common-approach: numerical test of the explicit construction (1.7), (6.2), (6.3) in one example of each class.
#   (A) Lambda empty, Omega Lipschitz with peaks at several scales;   (B) Omega = 0, Lambda with dense clusters (term dt omitted);
#   (C) both together.
# Everything is computed from the printed formulas: k, b from Lemma 2.2, L from (3.3) (with moderate parameters A, A' instead of the huge ones
# of the proof), u from (1.7), g from Proposition 5.1, |D|u = pi nu - g dx, R' = mu_0 = (|D|u+eta-pi nu_Lambda)/pi, N = R + a_1 x,
# s = N-[N]-1/2, w = u + pi h s, |O| = e^(-w).
# Independent check: O must be, up to a constant factor, e^(i pi sigma_1 x) times the canonical product over the points of Lambda and the jumps
# of [N].  Outside a bounded interval L is constant and g is constant, so the jumps form two arithmetic progressions and the product is
# evaluated with Gamma functions, without truncation.
import numpy as np
from scipy.special import gammaln
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(7)

# ---------- kernel of Lemma 2.2: psi = bump on (1,2)
gM, wM = leggauss(400); M_ = 1.5+.5*gM; psi = np.exp(-1/(1-np.minimum(gM**2, 1-1e-16))); psi /= np.sum(psi*wM)*.5; wpsi = psi*wM*.5
def psi_f(t):
    y = 2*t-3; out = np.zeros_like(t); m = abs(y) < 1; out[m] = np.exp(-1/(1-y[m]**2)); return out/NORM
NORM = np.sum(np.exp(-1/(1-np.minimum(gM**2, 1-1e-16)))*wM)*.5
gp, wp = leggauss(300); ph = np.pi/4*(gp+1); wph = wp*np.pi/4
def b_exact(s):                               # b(s) = int_0^(pi/2) psi(|s| sin phi) sin phi dphi
    s = np.abs(np.atleast_1d(s)).astype(float); out = np.zeros_like(s)
    for i, x in enumerate(s):
        if x > 1: up = np.arcsin(min(1., 2/x)); p = up/2*(gp+1); out[i] = np.sum(wp*up/2*psi_f(x*np.sin(p))*np.sin(p))
    return out
def k_exact(s):                               # k(s) = int psi(M) arccosh(M/|s|) dM
    s = np.abs(np.atleast_1d(s)).astype(float); out = np.zeros_like(s)
    for i, x in enumerate(s):
        if x < 2:
            lo = max(1., x); m = lo+(2-lo)*(gp+1)/2; out[i] = np.sum(wp*(2-lo)/2*psi_f(m)*np.arccosh(np.maximum(m/x, 1)))
    return out
# tables: k(s) + log s is smooth on [0,2];  b(s) s^2 as a function of 1/s for large s
sg = np.concatenate([[1e-9], np.linspace(1e-4, 2, 4001)]); kl = CubicSpline(sg, k_exact(sg)+np.log(sg))
bg1 = np.linspace(1, 4, 3001); bs1 = CubicSpline(bg1, b_exact(bg1)); q = np.linspace(1e-6, .26, 600); bs2 = CubicSpline(q, b_exact(1/q)/q**2)
def k(s): s = np.abs(s); return np.where(s < 2, kl(np.minimum(s, 2))-np.log(np.maximum(s, 1e-300)), 0.)
def b(s): s = np.abs(s); return np.where(s <= 1, 0., np.where(s < 4, bs1(np.clip(s, 1, 4)), bs2(1/np.maximum(s, 3.9))/np.maximum(s, 1)**2))
def Bint(s): return BI(np.clip(s, 0, 60))     # int_0^s b
ss = np.linspace(0, 60, 60001); BI = CubicSpline(ss, np.concatenate([[0], np.cumsum((b(ss[1:])+b(ss[:-1]))/2*np.diff(ss))]))

if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n')
    # ---------- Lemma 2.2: Fourier side of |D|k = pi delta - b, i.e. 2 pi xi k^(xi) + b^(xi) = pi
    g, w = leggauss(4000); s = 1+g; ws = w                                    # (0,2) for k
    sb = np.linspace(0, 4000, 4000001)
    for xi in (.13, .5, 1.7):
        kh = 2*(np.sum(ws*(kl(s)-0)*np.cos(2*np.pi*xi*s)) - np.sum(ws*np.log(s)*np.cos(2*np.pi*xi*s)))
        bb = b(sb)*np.cos(2*np.pi*xi*sb); bh = 2*np.trapezoid(bb, sb)
        print('Lemma 2.2: xi=%.2f  2 pi xi k^+b^ = %.7f  (pi = %.7f)' % (xi, 2*np.pi*xi*kh+bh, np.pi))
    print('   int b = %.8f,  b >= 0: %s,  k-log(1/s) in [0, log 4]: %s' % (2*np.trapezoid(b(sb), sb)+2*b(np.array([4000.]))[0]*4000, bool(b(sb).min() >= -1e-12), bool(min(k(s)+np.log(s)) >= -1e-9 and max(k(s)+np.log(s)) <= np.log(4)+1e-9)))

    # ---------- scale function (3.3)
    def make_L(c, l, A, Ap, L0):
        c, l = np.array(c, float), np.array(l, float)
        def L(x):
            x = np.asarray(x, float); r = np.full(x.shape, 0.)
            for cj, lj in zip(c, l): r = np.maximum(r, A*lj*(1+np.abs(x-cj)/(Ap*lj))**-2*np.minimum(1, np.abs(x)/abs(cj))**2)
            return L0+r
        return L
    def build(name, Lam, LamL, Om, L, with_dt, sig, X, h, K):
        """grid x in [-X,X]; outside [-X,X] the function L is treated as constant (= its limit L0)"""
        n = int(round(2*X/h)); x = -X+h*(np.arange(n)+.5); Lx = L(x); L0 = L(np.array([1e9]))[0]
        u = np.zeros(n); g_ = np.zeros(n)
        for lam, Ll in zip(Lam, LamL): z = (x-lam)/Ll; u += k(z); g_ += b(z)/Ll
        if with_dt:                                                            # singular part by exact cell integration of -log
            for i0 in range(0, n, 2000):
                xi_ = x[i0:i0+2000]; Z = (xi_[:, None]-x[None, :])
                D = np.abs(Z)/Lx[None, :]; kk = np.where(D < 2, kl(np.minimum(D, 2)), 0.)*h
                m = D < 2; a_ = np.abs(Z[m]); LL = np.broadcast_to(Lx, D.shape)[m]
                F = lambda t: t*np.log(np.abs(t)/LL+1e-300)-t
                kk[m] -= F(a_+h/2)-F(a_-h/2); u[i0:i0+2000] += kk.sum(1); g_[i0:i0+2000] += (b(D)/Lx[None, :]).sum(1)*h
            tail = lambda e: (np.pi/2-Bint(np.minimum(e/L0, 60))) + np.where(e/L0 > 60, 0, 0)      # contribution of |t|>X with L = L0
            g_ += tail(X-x)+tail(X+x)
            e1, e2 = (X-x)/L0, (X+x)/L0; Kt = lambda e: KI(np.minimum(e, 2)); u += L0*(KI(2.)-Kt(e1)+KI(2.)-Kt(e2))
        base = np.pi if with_dt else 0.                                       # |D|u = pi nu_Lambda + base - g
        sigp = (g_.max()-base)/np.pi+1e-9; eta = np.pi*max(sigp, 1e-9)
        dens = (base-g_+eta)/np.pi                                            # density of mu_0
        assert dens.min() > -1e-9; assert sig > sigp
        s1 = .5*(sig+eta/np.pi); a1 = s1-eta/np.pi
        dN = dens+a1; edge = -X+h*np.arange(n+1); Ned = np.concatenate([[0], np.cumsum(dN*h)]); Ned -= np.interp(0., edge, Ned); Ned += .37
        lo, hi = int(np.ceil(Ned[0])), int(np.floor(Ned[-1])); J = np.interp(np.arange(lo, hi+1), Ned, edge)   # jumps of [N]
        rho = np.array([dN[0], dN[-1]])                                       # densities outside (constant there up to the tails of b)
        # log|canonical product|: finite part, and two arithmetic progressions J[-1]+j/rho1, J[0]-j/rho0, j>=1
        pts = np.concatenate([Lam, J]); lp = np.zeros(n)
        for p in pts: lp += np.log(np.abs(x-p)+1e-300)
        lp += gammaln(1+(J[-1]-x)*rho[1])*-1 + gammaln(1+(x-J[0])*rho[0])*-1
        lp -= x*0
        # printed formula: -w = -u - pi h s, h s by exact integration of the piecewise linear s on [-X,X] plus the two periodic tails
        # (pi h s)(x) = pv int s(t)/(x-t) dt + const;  int over a piece where s = s0 + m (t-t0):  computed on the grid cells
        bp = np.unique(np.concatenate([edge, J])); Nb = np.interp(bp, edge, Ned)
        mid = .5*(Nb[1:]+Nb[:-1]); fl = np.floor(mid); sl, sr = Nb[:-1]-fl-.5, Nb[1:]-fl-.5
        hs = np.zeros(n); a, c_ = bp[:-1], bp[1:]; mm = (sr-sl)/(c_-a)
        for i0 in range(0, n, 1000):
            X_ = x[i0:i0+1000][:, None]; la = np.log(np.abs(X_-a[None])+1e-300); lc = np.log(np.abs(X_-c_[None])+1e-300)
            hs[i0:i0+1000] = np.sum((sl[None]+mm[None]*(X_-a[None]))*(la-lc)-mm[None]*(c_-a)[None], 1)
        T = 4000                                                              # periodic tails, T periods on each side
        for side in (1, -1):
            r = rho[1] if side > 0 else rho[0]; N0 = Ned[-1] if side > 0 else Ned[0]; frac = N0-np.floor(N0)
            br = np.concatenate([[0.], ((1-frac if side > 0 else frac)+np.arange(T))/r])
            v0 = frac-.5 if side > 0 else frac-.5
            for j in range(T):
                p0, p1 = br[j], br[j+1]
                if side > 0: s0, s1_ = (v0, .5) if j == 0 else (-.5, .5)
                else: s0, s1_ = (v0, -.5) if j == 0 else (.5, -.5)
                if j < 60:
                    A0, A1 = side*(X+p0), side*(X+p1); aa, cc = (A0, A1) if side > 0 else (A1, A0); sa, sc = (s0, s1_) if side > 0 else (s1_, s0)
                    m_ = (sc-sa)/(cc-aa) if cc > aa else 0.; hs += (sa+m_*(x-aa))*(np.log(np.abs(x-aa)+1e-300)-np.log(np.abs(x-cc)+1e-300))-m_*(cc-aa)
                else:                                                         # Taylor: int s/(x-t) over a full period = -(1/(12 r^2))/(x-t)^2 * side...
                    tm = side*(X+.5*(p0+p1)); hs += (1/(12*r**2))/(x-tm)**2
        lw = -u-hs
        diff = lw-lp; I = np.abs(x) < .8*X; near = np.min(np.abs(x[:, None]-pts[None, :]), 1) > 2*h if len(pts)*n < 4e7 else np.ones(n, bool)
        d = diff[I & near]; print('(%s) sigma=%.3f, sup g/pi-%d = %.4f = sigma\' ; jumps of [N]: %d, #Lambda = %d' % (name, sig, int(with_dt), sigp, len(J), len(Lam)))
        print('    -w (formula) minus log|canonical product|: mean %.4f, max deviation %.1e   (range of -w: %.1f ... %.1f)' % (d.mean(), np.abs(d-np.median(d)).max(), lw[I].min(), lw[I].max()))
        # bound (6.5): -w + P_1*u - sum log|x-lam| <= C + C2 log(2+|x|)
        Pk = h/np.pi/((x[:2*int(20/h)+1]-x[int(20/h)])**2+1); P1u = np.convolve(u, Pk/Pk.sum(), 'same')
        S = np.zeros(n)
        for lam in Lam: z = np.abs(x-lam); S += np.where(z < 1, np.log(z+1e-300), 0)
        E = lw+P1u-S; E = E[I]; print('    max of -w + P_1*u - sum_{|x-lam|<1} log|x-lam| = %.2f  (bound (6.5): C + C_2 log(2+|x|)); max of u = %.1f, min of u = %.1f' % (E.max(), u[I].max(), u[I].min()))
        if Om is not None: print('    max of -w + Omega = %.2f, max Omega = %.1f; min over the peaks of (u - Omega) = %.1f' % ((lw+Om(x))[I].max(), Om(x).max(), (u-Om(x))[Om(x) > .5*Om(x).max()].min()))
        # spectrum: f = O E, sampled with step h; DFT mass outside [0,sigma]
        cx = np.concatenate([Lam, J]); cnt = np.searchsorted(np.sort(cx), x); sgn = (-1.)**cnt
        a_e = (sig-s1)/K; lam_ = np.pi*a_e*x; Emod = (np.sin(lam_)/lam_)**K; f = sgn*np.exp(lp-lp.max())*Emod*np.exp(1j*np.pi*sig*x)
        Ff = np.fft.fft(f); xi = np.fft.fftfreq(n, h); out = (xi < -.02) | (xi > sig+.02)
        print('    spectrum: L2 mass of the DFT of f outside [-0.02, sigma+0.02]: %.1e of the total' % np.sqrt(np.sum(abs(Ff[out])**2)/np.sum(abs(Ff)**2)), flush=True)
    gk, wk = leggauss(2000); kk_ = 1+gk; se = np.linspace(0, 2, 4001)
    KIv = np.concatenate([[0], np.cumsum([(se[i+1]-se[i])/2*np.sum(leggauss(6)[1]*(kl(se[i]+(se[i+1]-se[i])*(leggauss(6)[0]+1)/2))) for i in range(4000)])])
    KI0 = CubicSpline(se, KIv); KI = lambda e: KI0(e)-(np.asarray(e)*np.log(np.maximum(e, 1e-300))-e)
    # ---------- examples
    X, h = 1500., .05
    cs = [60., 150., 400., -90., -300.]; hs_ = [6., 10., 16., 7., 12.]
    Om = lambda x: np.max([np.maximum(0, H-np.abs(x-c)) for c, H in zip(cs, hs_)], 0)
    L = make_L(cs, [2*H for H in hs_], 2., 8., 6.)
    build('A', np.array([]), [], Om, L, True, .9, X, h, 6)
    base = [t for t in np.arange(-900, 900, 5.)+.3]; cl = []
    for c, l in ((80., 4.), (200., 8.), (-150., 6.), (520., 12.)): cl += list(np.linspace(c-l/2, c+l/2, int(2*l)))
    Lam = np.sort(np.array(base+cl)); cc = [80., 200., -150., 520.]; ll = [12., 24., 18., 36.]
    LB = make_L(cc, ll, 2., 8., 12.)
    build('B', Lam, LB(Lam), None, LB, False, .75, X, h, 6)
    LC = make_L(cs+cc, [2*H for H in hs_]+ll, 2., 8., 12.)
    build('C', Lam, LC(Lam), Om, LC, True, 1.2, X, h, 6)
