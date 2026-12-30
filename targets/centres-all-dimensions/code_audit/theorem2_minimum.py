# Curated by Paata Ivanisvili
# N121, audit of constructor_A.md, Theorem 2 (d=4): minimum of the margin of (2.3) over concave sigma, floating point, own formulas (not a proof).
# margin(rho,sigma) = (1/rho) int M dnu + (c_*/rho) G_b - (C_*/3) r ; G_b from (b) with all h and the concave envelope of the lower bound of F, A from the iteration.  Usage: seed runs
import sys, numpy as np, cma, warnings
from math import sqrt, pi, gamma
warnings.filterwarnings("ignore")
ka = sqrt(2*pi)/4; De = sqrt(2/pi)-ka; EG = sqrt(2)*gamma(2.5)/gamma(2); cs = 1-4*De/sqrt(2*pi); kp = ka-3*De; Cs = cs+2*De*EG; print("constants: kappa' %.6f c_* %.6f C_*/3 %.6f" % (kp, cs, Cs/3))
ph = (np.arange(300)+.5)/300*pi/2; dnu = 2/pi*(4*np.cos(ph)**3*np.sin(ph)+kp*EG*np.cos(ph)**3)*pi/600; th = np.tan(ph); print("nu mass %.6f, first moment %.6f, int (1-theta/2)+ dnu = %.6f" % (dnu.sum(), (th*dnu).sum(), (np.maximum(1-th/2, 0)*dnu).sum()))
def TT(A): al = np.sqrt(max(A*A-1, 0)); return (al-np.arctan(al)+kp*sqrt(pi/2)*(A-1))/2/pi
def Ainv(v):
    if v <= 0: return 1.
    lo, hi = 1., 2.
    while TT(hi) < v: hi *= 2
    for _ in range(45): m = (lo+hi)/2; lo, hi = (m, hi) if TT(m) <= v else (lo, m)
    return hi
def margin(rho, y, s, parts=False):                        # y nodes (0..1), s values, concave, max 1
    g = np.unique(np.concatenate([np.linspace(0, 1, 160), np.minimum(rho*np.geomspace(1e-3, 30, 160), 1), y])); g = g[(g >= 0) & (g <= 1)]; S = np.interp(g, y, s); d = np.diff(g); a, b = S[:-1], S[1:]
    I2 = d*(a*a+a*b+b*b)/3; I3 = d*(a+b)*(a*a+b*b)/4; r = I3.sum()/I2.sum(); M = np.maximum((rho*s[None]-th[:, None]*y[None]).max(1), 0); part = (M*dnu).sum()/rho
    zm = (g[1:]+g[:-1])/2; J2 = np.r_[0, np.cumsum(I2)]; J3 = np.r_[0, np.cumsum(I3/np.maximum(1-zm, 1e-9))]; Pi = J2[-1]-J2; G = 0.; A = 1e9
    for _ in range(12):
        An = Ainv(Cs/3*rho*r-cs*G)
        if An >= A-1e-7: break
        A = An; Y = A*J2+2*rho*J3; F = np.cbrt(np.where(Pi > 1e-14, Pi/(Pi+Y+1e-300), 0)); F[-1] = 0; idx = [0]
        for i in range(1, len(g)):
            while len(idx) > 1 and (F[idx[-1]]-F[idx[-2]])*(g[i]-g[idx[-2]]) <= (F[i]-F[idx[-2]])*(g[idx[-1]]-g[idx[-2]]): idx.pop()
            idx.append(i)
        x, f = g[idx], F[idx]; G = max(0, (np.diff(x)*(f[1:]+f[:-1])*(f[1:]**2+f[:-1]**2)/4).sum()-.25)
    return (part+cs*G/rho-Cs/3*r, part, cs*G/rho, Cs/3*r, A) if parts else part+cs*G/rho-Cs/3*r
def shape(rho, w):                                         # concave function from nonnegative weights of hats at fixed places
    P = np.unique(np.minimum(np.r_[rho*np.array([.1, .3, .7, 1.5, 3, 6]), .02, .1, .25, .5, .75, .95], .999)); w = np.abs(w[:len(P)+2]); y = np.r_[0, P, 1]; H = np.minimum(y[:, None]/P[None], (1-y[:, None])/(1-P[None])); s = H @ w[:len(P)]+w[-2]*(1-y)+w[-1]*y; return y, s/max(s.max(), 1e-12)
if __name__ == "__main__":
    seed, runs = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); glob = (9, None)
    for rho in (1e-3, .02, .06, .1, .2, .4, .6, .8, 1., 1.2, 1.5, 1.9):
        best = (9, None)
        for r in range(runs):
            es = cma.CMAEvolutionStrategy(rng.uniform(0, 1, 14)*(rng.random(14) < .5), .3, dict(verbose=-9, maxfevals=1500, seed=int(rng.integers(1, 1e6)))); es.optimize(lambda x: margin(rho, *shape(rho, x)))
            if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
        y, s = shape(rho, best[1]); m = margin(rho, y, s, True); print("rho %.3f: min margin %.4f  (M-part %.4f, G-part %.4f, right side %.4f, A %.3f)  sigma at 0: %.2f, T %.2f, at 1: %.2f" % (rho, *m, s[0], y[s.argmax()], s[-1]), flush=True)
