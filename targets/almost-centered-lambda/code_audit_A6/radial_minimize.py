# Curated by Paata Ivanisvili
"""Attack on the theorem of constructor_A6.md (n = 3, p = 3) inside the class of ALL radial functions.  Evidence only.
f(x) = phi(log|x|)/|x| with phi >= 0 periodic in log|x| (period T): this is the limit of infinitely many scales, end effects are absent.
In dimension 3 the mean of a radial function over a ball has explicit weights; for phi constant on the cells the means are exact.
J(phi) = (int (M_lambda f)^3 - int f^3)/int f^3 per period is minimized by a subgradient method from many starts.  Claim to be attacked: J >= c lambda."""
import numpy as np
rng = np.random.default_rng(1)

def cellweights(al, r, edges):
    """int over cells (in u = log rho) of w(rho) du, w = density of |a + rU|, |a| = al, divided by rho (so that phi = const gives |x| * mean of 1/|.|)"""
    e = np.exp(edges)
    def prim(rho):                                    # primitive of (3/(4 r^3 al)) (r^2 - (al - rho)^2) d rho   (= w(rho) d rho/rho on the lens part)
        return 3/(4*r**3*al)*(r*r*rho + (al - rho)**3/3)
    lo, hi = abs(al - r), al + r
    a, b = np.clip(e[:-1], lo, hi), np.clip(e[1:], lo, hi)
    W = np.where(b > a, prim(b) - prim(a), 0)
    if r > al:                                        # full spheres rho < r - al: w = 3 rho^2/r^3
        a, b = np.minimum(e[:-1], r - al), np.minimum(e[1:], r - al)
        W += 3/(2*r**3)*(b*b - a*a)
    return W

def kernels(lam, dl):
    lo, hi = int(5/dl), int(3.2/dl)
    edges = (np.arange(-lo, hi + 1) - .5)*dl
    out = []
    for r in np.concatenate([np.geomspace(max(.02, dl/2), .7, 16), np.linspace(.75, 1.6, 30), np.geomspace(1.7, 20, 18)]):
        for sg in (-1, -.5, 0, .5, 1):
            al = abs(1 + sg*lam*r)
            if al < 1e-9: al = 1e-9
            out.append(cellweights(al, r, edges))
    return np.array(out), lo

def J_and_grad(psi, KF, KFc):
    phi = np.exp(psi - psi.max()); n = len(phi)
    A = np.fft.irfft(np.fft.rfft(phi)[None, :]*KFc, n, axis=1)              # correlation sum_m K[m] phi[i+m]
    k = A.argmax(0); M = np.maximum(A[k, np.arange(n)], phi); own = M <= phi
    S = np.sum(phi**3); J = np.sum(M**3)/S - 1
    G = np.zeros_like(phi); w = 3*M**2
    G[own] += w[own]
    act = np.unique(k[~own]); B = np.zeros((len(act), n))
    for q, kk in enumerate(act):
        s = (~own) & (k == kk); B[q, s] = w[s]
    if len(act): G += np.fft.irfft((np.fft.rfft(B, axis=1)*KF[act]).sum(0), n)
    return J, (G/S - (J + 1)*3*phi**2/S)*phi

def run(lam, T, dl, starts, iters):
    n = int(round(T/dl)); K, lo = kernels(lam, dl)
    L = np.zeros((len(K), n))
    for m in range(K.shape[1]): L[:, (m - lo) % n] += K[:, m]
    KF = np.fft.rfft(L, axis=1); KFc = np.conj(KF)
    x = np.arange(n)*dl; best = (9e9, None)
    base = J_and_grad(np.zeros(n), KF, KFc)[0]
    for st in range(starts):
        g = lam*rng.uniform(0, 3)
        psi = [np.zeros(n), g*x, -g*x, rng.uniform(.1, 2)*np.cos(2*np.pi*rng.integers(1, 6)*x/T), np.cumsum(rng.normal(size=n))*np.sqrt(dl)*.5][st % 5].copy()
        if st % 5 == 4: psi -= np.linspace(0, psi[-1], n)
        if st >= 5: psi += .1*np.convolve(rng.normal(size=n), np.ones(7)/7, 'same')
        m, v = np.zeros(n), np.zeros(n); lr0 = .03
        for it in range(iters):
            J, G = J_and_grad(psi, KF, KFc)
            if J < best[0]: best = (J, psi.copy())
            m = .9*m + .1*G; v = .999*v + .001*G*G
            psi -= lr0*(1 - it/iters)**1.5*m/(np.sqrt(v) + 1e-12)
    return base, best

if __name__ == "__main__":
    for lam in (0.4, 0.2, 0.1, 0.05, 0.025):
        T = max(6.0, 1.5/lam); dl = min(.05, lam*.5)
        base, (J, psi) = run(lam, T, dl, 15, 1500)
        phi = np.exp(psi - psi.max())
        print(f"lambda={lam:6.3f} period T={T:5.1f} cell={dl:.4f}: J(1/|x|)/lambda = {base/lam:.3f}   min J/lambda = {J/lam:.3f}   min phi/max phi of the minimizer = {phi.min():.3g}", flush=True)
        np.savetxt(f"/tmp/acl/min_{lam}.txt", phi)
