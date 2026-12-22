# Curated by Paata Ivanisvili
"""Attack on the theorem of constructor_A7.md inside the class of ALL radial functions, any n >= 3, p = n/(n-2).  Evidence only.
f(x) = phi(log|x|) |x|^(2-n), phi >= 0 constant on the cells of a grid in log|x| and periodic with a long period (one or several bumps per period, no end effects).
(int (M_lambda f)^p - int f^p)/int f^p = J(phi) is minimized by a subgradient descent from many starts.  Claim under attack: J >= c_n lambda."""
import numpy as np, sys, time
from scipy.special import betainc
GX, GW = np.polynomial.legendre.leggauss(8)

def frac(n, rho, al, r):
    """part of the sphere |z| = rho that lies in the ball B(al*e, r)"""
    c = np.clip((rho*rho + al*al - r*r)/(2*rho*al), -1, 1); a = .5*betainc((n - 1)/2, .5, 1 - c*c)
    return np.where(c >= 0, a, 1 - a)

def cellweights(n, al, r, edges):
    """int over the cell of (mean over B(al e, r) of delta(|z| - rho)) rho^(2-n) d rho, = int n rho r^-n frac(rho) d rho"""
    e = np.exp(edges); lo, hi = abs(al - r), al + r
    W = np.zeros(len(e) - 1)
    a, b = np.clip(e[:-1], lo, hi), np.clip(e[1:], lo, hi); s = np.nonzero(b > a)[0]
    h = (b[s] - a[s])/2; x = (a[s] + b[s])[:, None]/2 + h[:, None]*GX
    W[s] = h*((n*x/r**n*frac(n, x, al, r))@GW)
    if r > al:
        a, b = np.minimum(e[:-1], r - al), np.minimum(e[1:], r - al); W += n/(2*r**n)*(b*b - a*a)
    elif lo > e[0] and hi < e[-1]: W *= al**(2.0 - n)/W.sum()        # |z|^(2-n) is harmonic in the ball: the exact sum of the weights (removes the quadrature error of tiny balls, even n)
    return W

def setup(n, lam, T, dl):
    N = int(round(T/dl)); lo, hi = int(5/dl), int(3.2/dl); edges = (np.arange(-lo, hi + 1) - .5)*dl; K = []
    for r in np.concatenate([np.geomspace(max(.02, dl/2), .7, 14), np.linspace(.75, 1.6, 26), np.geomspace(1.7, 20, 16)]):
        for sg in (-1, -.5, 0, .5, 1): K.append(cellweights(n, max(abs(1 + sg*lam*r), 1e-9), r, edges))
    K = np.array(K); L = np.zeros((len(K), N))
    for m in range(K.shape[1]): L[:, (m - lo) % N] += K[:, m]
    KF = np.fft.rfft(L, axis=1); return N, KF, np.conj(KF), K

def J_and_grad(psi, KF, KFc, p):
    phi = np.exp(psi - psi.max()); N = len(phi)
    A = np.fft.irfft(np.fft.rfft(phi)[None, :]*KFc, N, axis=1); k = A.argmax(0); M = np.maximum(A[k, np.arange(N)], phi); own = M <= phi
    S = np.sum(phi**p); J = np.sum(M**p - phi**p)/S; G = np.zeros_like(phi); w = p*M**(p - 1); G[own] += w[own]
    act = np.unique(k[~own]); B = np.zeros((len(act), N))
    for q, kk in enumerate(act): s = (~own) & (k == kk); B[q, s] = w[s]
    if len(act): G += np.fft.irfft((np.fft.rfft(B, axis=1)*KF[act]).sum(0), N)
    return J, (G/S - (J + 1)*p*phi**(p - 1)/S)*phi

def descend(psi, KF, KFc, p, iters, lr0):
    best = (9e9, None); m, v = np.zeros_like(psi), np.zeros_like(psi)
    for it in range(iters):
        J, G = J_and_grad(psi, KF, KFc, p)
        if J < best[0]: best = (J, psi.copy())
        m = .9*m + .1*G; v = .999*v + .001*G*G; psi = psi - lr0*(1 - it/iters)**1.5*m/(np.sqrt(v) + 1e-14)
    return best

if __name__ == "__main__":
    rng = np.random.default_rng(3); lams = [float(x) for x in sys.argv[2].split(',')]
    for n in [int(x) for x in sys.argv[1].split(',')]:
        p = n/(n - 2)
        for lam in lams:
            dl = .05; res = []; t0 = time.time()
            for a, kind in ((3, 'grow'), (10, 'grow'), (30, 'grow'), (0, 'flat'), (8, 'bumps'), (20, 'updown')):
                g = max(a*lam, .02)
                if g > 1.5: continue
                T = min(12 + 3.5/g, 120) if kind != 'flat' else 12.0
                N, KF, KFc, K = setup(n, lam, T, dl); x = np.arange(N)*dl; top = T - 8.0
                if kind == 'grow': psi = np.maximum(np.where(x <= top, g*(x - top), -(n - 1)*(x - top)), -14)
                elif kind == 'flat': psi = np.zeros(N); base = J_and_grad(psi, KF, KFc, p)[0]/lam; psi = psi + .05*rng.normal(size=N)
                elif kind == 'updown': psi = np.maximum(-g*np.abs(x - T/2), -8)
                else:
                    psi = np.full(N, -9.); per = T/3
                    for b in range(3): psi = np.maximum(psi, np.where((x > b*per) & (x < (b + 1)*per - 4), g*(x - (b + 1)*per + 4) + rng.uniform(-1, 0), -9))
                J, q = descend(psi, KF, KFc, p, 700, .012); res.append((J/lam, kind, a, q, T))
            r = min(res, key=lambda z: z[0]); q = r[3] - r[3].max(); i = int(q.argmax()); up = np.nonzero(np.roll(q, -i - 1)[::-1] < -1)[0]
            print(f"n={n} lambda={lam:6.3f}: |x|^(2-n): J/lambda={base:.2f};  min J/lambda={r[0]:.3f} ({r[1]}, a={r[2]}, period {r[4]:.0f}); all: " + " ".join(f"{z[1]}{z[2]}:{z[0]:.3f}" for z in res)
                  + f"; growth from max/e to max over {up[0]*dl*lam if len(up) else np.nan:.3f}/lambda; {time.time() - t0:.0f} s", flush=True)
