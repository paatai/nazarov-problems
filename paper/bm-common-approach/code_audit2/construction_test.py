# Curated by Paata Ivanisvili
# Paper audit 2, bm-common-approach: numerical test of the explicit construction (1.7), (6.2), (6.3) in one example of each class.
#   (A) Lambda empty, Omega Lipschitz with peaks at several scales;   (B) Omega = 0, Lambda with dense clusters (term dt omitted);
#   (C) both together.
# Everything is computed from the printed formulas: k, b from Lemma 2.2, L from (3.3) (with moderate parameters A, A' instead of the huge ones
# of the proof), u from (1.7), g from Proposition 5.1, |D|u = pi nu - g dx, R' = mu_0 = (|D|u+eta-pi nu_Lambda)/pi, N = R + a_1 x,
# s = N-[N]-1/2, w = u + pi h s, |O| = e^(-w).
# Independent check: O must be, up to a constant factor, e^(i pi sigma_1 x) times the canonical product over the points of Lambda and the jumps
# of [N].  For |t| > X the function L is constant; there the jumps are replaced by two arithmetic progressions of density sigma_1 (Gamma
# functions) and the integral of the remaining density (g-correction), so the product is not truncated.  Second check: the DFT of f = O E,
# built from the printed formula for |O|, the sign changes at Lambda and at the jumps, and the factor e^(i pi sigma x).
import numpy as np
from scipy.special import gammaln
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss

# ---------- kernel of Lemma 2.2: psi = bump on (1,2)
gM, wM = leggauss(200)
def psi_f(t):
    y = 2*t-3; out = np.zeros_like(t); m = abs(y) < 1; out[m] = np.exp(-1/(1-y[m]**2)); return out/NORM
NORM = np.sum(np.exp(-1/(1-np.minimum(gM**2, 1-1e-16)))*wM)*.5
gp, wp = leggauss(120)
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
sg = np.concatenate([[1e-9], np.linspace(1e-4, 2, 1501)]); kl = CubicSpline(sg, k_exact(sg)+np.log(sg))
bg1 = np.linspace(1, 4, 1501); bs1 = CubicSpline(bg1, b_exact(bg1)); q = np.linspace(1e-6, .26, 600); bs2 = CubicSpline(q, b_exact(1/q)/q**2)
def k(s): s = np.abs(s); return np.where(s < 2, kl(np.minimum(s, 2))-np.log(np.maximum(s, 1e-300)), 0.)
def b(s): s = np.abs(s); return np.where(s <= 1, 0., np.where(s < 4, bs1(np.clip(s, 1, 4)), bs2(1/np.maximum(s, 3.9))/np.maximum(s, 1)**2))
ss = np.linspace(0, 60, 24001); BI = CubicSpline(ss, np.concatenate([[0], np.cumsum((b(ss[1:])+b(ss[:-1]))/2*np.diff(ss))]))     # int_0^s b
M3 = np.sum(psi_f(1.5+.5*gM)*(1.5+.5*gM)**3*wM)*.5
def B1(s): s = np.maximum(s, 1e-12); return np.where(s < 60, BI(np.minimum(s, 60)), np.pi/2-1.5/np.maximum(s, 60)-M3/6/np.maximum(s, 60)**3)     # tail of b: M/s^2 + M^3/(2 s^4) + ...

if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n')
    # ---------- Lemma 2.2: Fourier side of |D|k = pi delta - b, i.e. 2 pi xi k^(xi) + b^(xi) = pi
    g, w = leggauss(800); s = 1+g; ws = w                                    # (0,2) for k
    sb = np.linspace(0, 400, 400001)
    for xi in (.13, .5, 1.7):
        kh = 2*(np.sum(ws*(kl(s)-0)*np.cos(2*np.pi*xi*s)) - np.sum(ws*np.log(s)*np.cos(2*np.pi*xi*s)))
        bb = b(sb)*np.cos(2*np.pi*xi*sb); bh = 2*np.trapezoid(bb, sb)
        print('Lemma 2.2: xi=%.2f  2 pi xi k^+b^ = %.7f  (pi = %.7f)' % (xi, 2*np.pi*xi*kh+bh, np.pi))
    print('   int b = %.8f,  b >= 0: %s,  k-log(1/s) in [0, log 4]: %s' % (2*np.trapezoid(b(sb), sb)+2*b(np.array([400.]))[0]*400, bool(b(sb).min() >= -1e-12), bool(min(k(s)+np.log(s)) >= -1e-9 and max(k(s)+np.log(s)) <= np.log(4)+1e-9)))

    # ---------- scale function (3.3)
    def make_L(c, l, A, Ap, L0):
        c, l = np.array(c, float), np.array(l, float)
        def L(x):
            x = np.asarray(x, float); r = np.full(x.shape, 0.)
            for cj, lj in zip(c, l): r = np.maximum(r, A*lj*(1+np.abs(x-cj)/(Ap*lj))**-2*np.minimum(1, np.abs(x)/abs(cj))**2)
            return L0+r
        return L
    def build(name, Lam, LamL, Om, L, with_dt, sig, X, H, h, K):
        """Smooth quantities (part of u from dt, g, N) on the coarse grid of step H; f on the grid of step h.  Outside [-X,X] L = L0."""
        L0 = L(np.array([1e9]))[0]; m = int(round(2*X/H)); xc = -X+H*(np.arange(m)+.5); Lc = L(xc)
        x = -X+h*(np.arange(int(round(2*X/h)))+.5); n = len(x)
        def usmooth(y):                       # int k((y-t)/L(t)) dt, t in [-X,X] by exact integration of -log on cells, |t|>X with L = L0
            D = np.abs(y[:, None]-xc[None]); r = D/Lc[None]; F = lambda t: np.where(t == 0, 0, t*np.log(np.abs(t)/Lc[None]+1e-300)-t)
            v = np.where(r < 2, kl(np.minimum(r, 2))*H-(F(D+H/2)-F(D-H/2)), 0).sum(1); e1, e2 = (X-y)/L0, (X+y)/L0
            return v+L0*(2*KI(2.)-KI(np.minimum(e1, 2))-KI(np.minimum(e2, 2)))
        def gfun(y):
            v = np.zeros(len(y))
            for lam, Ll in zip(Lam, LamL): v += b((y-lam)/Ll)/Ll
            if with_dt:
                v += (b((y[:, None]-xc[None])/Lc[None])/Lc[None]).sum(1)*H; v += np.pi-B1((X-y)/L0)-B1((X+y)/L0)
            return v
        gc = gfun(xc); base = np.pi if with_dt else 0.
        u = CubicSpline(xc, usmooth(xc))(x) if with_dt else np.zeros(n)
        for lam, Ll in zip(Lam, LamL): u += k((x-lam)/Ll)
        sigp = (gc.max()-base)/np.pi; eta = np.pi*sigp; assert sig > sigp > 0
        a1 = .5*(sig-sigp); s1 = sigp+a1; dN = np.maximum((base-gc+eta)/np.pi, 0)+a1          # N' = mu_0 + a_1
        edge = -X+H*np.arange(m+1); Ned = np.concatenate([[0], np.cumsum(dN*H)]); Ned += .37-np.interp(0., edge, Ned)
        J = np.interp(np.arange(np.ceil(Ned[0]), np.floor(Ned[-1])+1), Ned, edge); rho = (s1, s1)
        pts = np.concatenate([Lam, J]); lp = np.zeros(n)
        for p_ in pts: lp += np.log(np.abs(x-p_)+1e-300)
        lp -= gammaln(1+(J[-1]-x)*s1)+gammaln(1+(x-J[0])*s1)
        te = X*np.exp(np.linspace(0, 12, 6001)); tm_ = np.sqrt(te[1:]*te[:-1]); dt_ = np.diff(te)      # density of jumps minus sigma_1 for |t| > X
        for sd in (1, -1):
            ex = np.zeros(len(tm_))
            for lam, Ll in zip(Lam, LamL): ex -= b((sd*tm_-lam)/Ll)/Ll/np.pi
            if with_dt:
                q0 = np.pi-(B1((tm_+X)/L0)-B1((tm_-X)/L0))
                for i0 in range(0, len(tm_), 500): q0[i0:i0+500] += (b((sd*tm_[i0:i0+500, None]-xc[None])/Lc[None])/Lc[None]).sum(1)*H
                ex += (np.pi-q0)/np.pi
            xs_ = np.linspace(-X, X, 401); vv = np.array([np.sum(ex*np.log(np.abs(1-y/(sd*tm_)))*dt_) for y in xs_*.999]); lp += CubicSpline(xs_, vv)(x)
        # pi h s, up to a constant: s is piecewise linear with break points at the coarse edges and at the jumps
        bp = np.unique(np.concatenate([edge, J])); Nb = np.interp(bp, edge, Ned); fl = np.floor(.5*(Nb[1:]+Nb[:-1])); a, c = bp[:-1], bp[1:]
        sl, sr = Nb[:-1]-fl-.5, Nb[1:]-fl-.5; mm = (sr-sl)/(c-a); hs = np.zeros(n)
        for i0 in range(0, n, 1000):
            y = x[i0:i0+1000][:, None]; hs[i0:i0+1000] = np.sum((sl+mm*(y-a))*(np.log(np.abs(y-a)+1e-300)-np.log(np.abs(y-c)+1e-300))-mm*(c-a), 1)
        for side, r, N0 in ((1, rho[1], Ned[-1]), (-1, rho[0], Ned[0])):                        # tails: s is periodic outside [-X,X]
            fr = N0-np.floor(N0); d0 = (1-fr if side > 0 else fr)/r
            A, C, sA, sC = (X, X+d0, fr-.5, .5) if side > 0 else (-X-d0, -X, -.5, fr-.5)
            for jj in range(41):
                if C-A > 1e-12: q_ = (sC-sA)/(C-A); hs += (sA+q_*(x-A))*(np.log(np.abs(x-A)+1e-300)-np.log(np.abs(x-C)+1e-300))-q_*(C-A)
                sA, sC = -.5, .5
                A, C = (C, C+1/r) if side > 0 else (A-1/r, A)
            jj = np.arange(4000)[:, None]; tm = side*(X+d0+(40.5+jj)/r); hs += np.sum(1/(12*r*r*(x[None]-tm)**2), 0)+1/(12*r)/(np.abs(tm[-1]-x)+.5/r)
        lw = -u-hs; I = np.abs(x) < .75*X; srt = np.sort(pts); k_ = np.searchsorted(srt, x)
        near = np.minimum(np.abs(x-srt[np.clip(k_, 0, len(srt)-1)]), np.abs(x-srt[np.clip(k_-1, 0, len(srt)-1)])) > .02
        d = (lw-lp)[I & near]; print('(%s) sigma\' = (sup g - %s)/pi = %.4f, sigma = %.2f; %d points of Lambda, %d jumps of [N] in [-X,X]' % (name, 'pi' if with_dt else '0', sigp, sig, len(Lam), len(J)))
        print('    log|O| by the formula (6.2) minus log|canonical product|: constant %.3f, max deviation from it %.1e;  range of log|O|: %.1f ... %.1f' % (np.median(d), np.abs(d-np.median(d)).max(), lw[I].min(), lw[I].max()))
        mP = int(40/h); tt = h*np.arange(-mP, mP+1); Pk = 1/(1+tt**2); P1u = np.convolve(u, Pk/Pk.sum(), 'same'); S = np.zeros(n)
        for lam in Lam: z = np.abs(x-lam); S += np.where(z < 1, np.log(z+1e-300), 0)
        E = (lw+P1u-S)[I]; print('    (6.5): max of log|O| + P_1*u - sum log|x-lambda| = %.2f, while u ranges over %.1f ... %.1f' % (E.max(), u[I].min(), u[I].max()))
        if Om is not None: O_ = Om(x); print('    max of log|O| + Omega = %.2f, max Omega = %.1f' % ((lw+O_)[I].max(), O_.max()))
        sgn = (-1.)**k_; ae = (sig-s1)/K; z = np.pi*ae*x; f = sgn*np.exp(lw-lw[I].max())*np.abs(np.sin(z)/z)**K*np.sign(np.sin(z)/z)**K*np.exp(1j*np.pi*sig*x)
        Ff = np.fft.fft(f); xi = np.fft.fftfreq(n, h); out = (xi < -.03) | (xi > sig+.03)
        print('    spectrum: relative L2 norm of the part of f^ outside [-0.03, sigma+0.03]: %.1e;  part in [sigma-0.1, sigma]: %.1e' % (np.sqrt(np.sum(abs(Ff[out])**2)/np.sum(abs(Ff)**2)), np.sqrt(np.sum(abs(Ff[(xi > sig-.1) & (xi <= sig)])**2)/np.sum(abs(Ff)**2))), flush=True)
    se = np.linspace(0, 2, 4001); KIv = np.concatenate([[0], np.cumsum((kl(se[1:])+kl(se[:-1])+4*kl((se[1:]+se[:-1])/2))/6*np.diff(se))])
    KI0 = CubicSpline(se, KIv); KI = lambda e: KI0(e)-(np.asarray(e)*np.log(np.maximum(e, 1e-300))-e)
    # ---------- examples
    X, H, h = 700., .5, .1
    cs = [40., 110., 260., -70., -200.]; hs_ = [5., 9., 14., 6., 11.]
    Om = lambda x: np.max([np.maximum(0, H_-np.abs(x-c)) for c, H_ in zip(cs, hs_)], 0)
    build('A', np.array([]), [], Om, make_L(cs, [2*t for t in hs_], 2., 6., 5.), True, .9, X, H, h, 8)
    base = list(np.arange(-430, 430, 5.)+.3); cl = []
    for c, l in ((60., 3.), (150., 6.), (-110., 5.), (330., 9.)): cl += list(np.linspace(c-l/2, c+l/2, int(2*l)))
    Lam = np.sort(np.array(base+cl)); cc = [60., 150., -110., 330.]; ll = [9., 18., 15., 27.]
    LB = make_L(cc, ll, 2., 6., 10.); build('B', Lam, LB(Lam), None, LB, False, .8, X, H, h, 8)
    LC = make_L(cs+cc, [2*t for t in hs_]+ll, 2., 6., 10.); build('C', Lam, LC(Lam), Om, LC, True, 1.3, X, H, h, 8)
