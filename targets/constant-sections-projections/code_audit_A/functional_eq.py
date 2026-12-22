# Curated by Paata Ivanisvili
# Audit A (d=3): the functional equation (3.3) computed from the definitions (3.1)-(3.2), own code.
#  mode 'check': (i) T, nu against (5.1),(5.2); (ii) nu(1)=1, (L1+L2)(1,t)=0; (iii) for random flat zeta-directions the right side of (3.4)
#               against the derivative of the maximal section function (Lemma 2.3), which was itself checked against finite differences.
#  mode 'Q':     condition (A4): (1-Q(z))/eps for the profile of the text, y0=1-h, eps -> 0.
import sys
from rev3 import *
from design import *
from math import lgamma, exp as fexp
AL = 1.5
GAM = [ld(mp.gamma(j + mpf(3)/2 + 1)/(mp.gamma(j + 1)*mp.gamma(mpf(3)/2))) for j in range(40)]; G32 = ld(mp.gamma(mpf(3)/2))
GY, GV = gauss(40)
def pmul(a, b):
    r = np.zeros(len(a) + len(b) - 1, LD)
    for i, u in enumerate(a): r[i:i + len(b)] += u*b
    return r
def padd(a, b):
    n = max(len(a), len(b)); r = np.zeros(n, LD); r[:len(a)] += a; r[:len(b)] += b; return r
class FE:
    def __init__(S, H1):
        S.K = Body(H1); H = np.asarray(H1, LD); h1 = pder(H); h2 = pder(h1); one = np.array([1, 0, -1], LD)
        S.p = padd(H, -np.concatenate([[LD(0)], h1])); S.q = padd(S.p, pmul(one, h2)); S.X = padd(np.concatenate([[LD(0)], H]), pmul(one, h1)); S.one = one
    def at(S, x, y0, deg=16):
        """tau, y_-, y_+, functions k_+-(x,t) and kappa_+-(x,t) (polynomials in u=y_+- - t)"""
        K = S.K; t = K.tau(x)
        for _ in range(2): t = t - K.AD(x, t)[1]/(ld(mp.pi)*x)
        ym, yp = K.ends(x, t); N = x*pmul(S.one, pmul(S.p, S.p)); d = -S.X.copy(); d[0] += t; N = padd(N, -(1 - x)*pmul(d, d)); out = [t, ym, yp]
        for sg, Y in ((1, yp), (-1, ym)):
            s = np.array([LD(sg)**k for k in range(60)]); Ns = N*s[:len(N)]                       # N(sg*y)=(Y-y) Q(y)
            Q = np.zeros(len(Ns) - 1, LD); Q[-1] = -Ns[-1]
            for i in range(len(Q) - 2, -1, -1): Q[i] = -Ns[i + 1] + Y*Q[i + 1]
            pq = pmul(S.p, S.q); pq = pq*s[:len(pq)]; ps = S.p*s[:len(S.p)]; g = lambda y: pval(pq, y)*y/np.sqrt(pval(Q, y))
            xi = (GY + 1)/2; w = GV/2
            def k(tt): return np.array([G32/(2*pval(ps, np.array([a]))[0]*a*a)*2*np.sum(w*g(a + (1 - xi*xi)*(Y - a))) for a in np.atleast_1d(tt)])
            U = max(float(Y - y0), 1e-3)*1.02; th = np.array([ld(mp.cos(mp.pi*(2*i + 1)/(2*(deg + 1)))) for i in range(deg + 1)]); u = LD(U)*(1 + th)/2; f = k(Y - u)
            A = mp.matrix(deg + 1, deg + 1); b = mp.matrix(deg + 1, 1)
            for i in range(deg + 1):
                r = mpf(1); ui = mpf(np.format_float_scientific(u[i]/LD(U), precision=22))
                for j in range(deg + 1): A[i, j] = r; r *= ui
                b[i] = mpf(np.format_float_scientific(f[i], precision=22))
            c = mp.lu_solve(A, b); kap = np.array([ld(c[j + 1]/mpf(U)**(j + 1))*GAM[j] for j in range(deg)], LD); out.append((k(np.array([Y], LD))[0], kap, Y))
        return out
    def quad(S, z, y0):
        """x with y_-(x)=z, then T, nu, L1(z,.), L2(z,.)"""
        x = z*z; 
        if z == 1: x = LD(1)
        else:
            f = lambda x: S.K.ends(x, S.K.tau(x))[0] - z; a, b = x, min(x + LD('1e-4'), LD(1) - LD('1e-9')); fa, fb = f(a), f(b)
            for _ in range(40):
                if fb == fa: break
                c = b - fb*(b - a)/(fb - fa); a, fa = b, fb; b = min(c, LD(1) - LD('1e-15')); fb = f(b)
                if abs(b - a) < LD('1e-17'): break
            x = b
        t, ym, yp, (kp, Cp, Yp), (km, Cm, Ym) = S.at(x, y0)
        return x, yp, km/kp, (lambda s: -pval(Cp, yp - s)/kp), (lambda s: pval(Cm, ym - s)/kp), kp, (kp, km, Cp, Cm, ym, yp)
if __name__ == '__main__':
    if sys.argv[1] == 'check':
        import pickle
        y0, pr, amp = sys.argv[2:5]; r = pickle.load(open('/tmp/work/n109_design_%s_%s_%s.pkl' % (y0, pr.replace(':', '_'), amp), 'rb')); de, be0 = prof(pr if pr.startswith('lp') else float(pr), float(y0)**-2)
        fe = FE(r['H1']); yl = ld(mpf(y0)); wt = Weight(yl, de, be0); gr = Grid(wt, 0.15); K1 = Body(r['H1'], gr)
        x, T, nu, L1, L2, kp, _ = fe.quad(LD(1), yl); s = np.linspace(float(yl), 1, 7).astype(LD); print('z=1: T-1=%.1e nu-1=%.1e  max|L1+L2|=%.1e  (max|L1|=%.2f)' % (T - 1, nu - 1, abs(L1(s) + L2(s)).max(), abs(L1(s)).max()))
        x, T, nu, L1, L2, kp, _ = fe.quad(yl, yl); print('z=y0: T-y0=%.1e  nu-1=%.6e (design %.6e)' % (T - yl, nu - 1, r['n0'] - 1))
        n = 12; rng = np.random.default_rng(3); co = (rng.normal(size=n)*0.6**np.arange(n)).astype(LD); E = lambda y: co@gr.E(y - yl, n); br = gr.br
        def integ(L, up):
            b = np.concatenate([br[br < up], [up]]); h = (b[1:] - b[:-1])/2; m0 = (b[1:] + b[:-1])/2; t = (m0[:, None] + h[:, None]*GX[None, :]).ravel(); w = (h[:, None]*GW[None, :]).ravel(); return np.sum(w*L(t)*E(t))
        for z in (0.72, 0.76, 0.82, 0.9, 0.97, 0.995):
            z = LD(z); x, T, nu, L1, L2, kp, (kp, km, Cp, Cm, ym, yp) = fe.quad(z, yl); rhs = 2*-kp*(E(np.array([T]))[0] - nu*E(np.array([z]))[0] - integ(L1, T) - integ(L2, z))
            lin = K1.lin(x, K1.tau(x), n).sum(axis=0)@co; print('   z=%.3f T-z=%.4e nu-1=%.4e   2 m kappa*(right side of (3.4)): %.12e   Lemma 2.3: %.12e   ratio-1 %.1e' % (z, T - z, nu - 1, rhs, lin, rhs/lin - 1))   # 2 m kappa x^{(3-d)/2}=2 for d=3
    else:
        de, be = prof(float(sys.argv[2])); eps = float(sys.argv[3])
        for h in [float(v) for v in sys.argv[4].split(',')]:
            y0 = 1 - mpf(repr(h)); fe = FE(H_from_beta(be, y0, eps)); yl = ld(y0); res = []
            for f in (0.0, 0.05, 0.15, 0.3, 0.5, 0.7, 0.85, 0.95, 0.99, 0.999):
                z = yl + (1 - yl)*LD(f); x, T, nu, L1, L2, kp, _ = fe.quad(z, yl)
                t1 = (GX + 1)/2*(z - yl) + yl; I1 = np.sum(GW/2*(z - yl)*abs(L1(t1) + L2(t1))*np.sqrt(1 - t1)); a, b = min(z, T), max(z, T); t2 = (GX + 1)/2*(b - a) + a; I2 = np.sum(GW/2*(b - a)*abs(L1(t2))*np.sqrt(1 - t2))
                Q = (np.sqrt((1 - T)/(1 - z)) + (I1 + I2)/np.sqrt(1 - z))/nu; res.append((f, float((1 - Q)/LD(eps)), float((nu - 1)/LD(eps)), float((T - z)/LD(eps)/(1 - z)), float(I1/np.sqrt(1 - z)/LD(eps)), float(I2/np.sqrt(1 - z)/LD(eps))))
            print('h=%g eps=%g: min (1-Q)/eps = %.3e' % (h, eps, min(v[1] for v in res)))
            for v in res: print('     (z-y0)/h=%.3f  (1-Q)/eps=%+.3e   n=%.3e  Xhat=%.3e  |L1+L2| term %.2e  |L1| term %.2e' % v, flush=True)
